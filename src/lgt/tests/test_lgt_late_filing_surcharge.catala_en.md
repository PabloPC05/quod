> Using Lgt_late_filing_surcharge

# Tests de frontera — recargos por declaración extemporánea sin requerimiento previo (art. 27 LGT)

Cada umbral del texto legal se prueba en sus puntos de frontera. Los umbrales son porcentajes y
plazos, no importes, así que la frontera se prueba en la magnitud en la que el texto la fija:

- **1 por ciento** (art. 27.2, párrafo primero): meses completos `0` y `1`, que dan el 1 por ciento
  del suelo y el 2 por ciento del primer mes completo.
- **1 por ciento por mes completo** (art. 27.2, párrafo primero): `0`, `1` y `2` meses completos.
- **12 meses** (art. 27.2, párrafo tercero): el día del duodécimo aniversario (`u`), el día anterior
  (`u-1`) y el día siguiente (`u+1`), que es la frontera del tránsito al 15 por ciento.
- **15 por ciento** (art. 27.2, párrafo tercero): la rama del 15 por ciento en `$0`, `$0.01` y un
  importe con céntimos.
- **25 por ciento** (art. 27.5): `$0`, `$0.01`, un importe que da céntimos exactos y un importe
  redondeado.
- **6 meses** (art. 27.2.a): el día de vencimiento (`u`, todavía dentro), el día anterior y el
  siguiente (`u+1`, fuera del plazo).

Las fechas de frontera son finales de mes y un 29 de febrero bisiesto (`boundary_dates`), que es
donde rompe el cómputo con `Date.add_round_down` (ADR 003, divergencia D-2).

## Artículo 27.1 y 27.3 — procedencia del recargo y compatibilidad con el período ejecutivo

```catala
#[test]
declaration scope Test_Late_filing_applicability_late_without_requirement:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability

scope Test_Late_filing_applicability_late_without_requirement:
  # Art. 27.1: presentación fuera de plazo, sin requerimiento previo y sin ingreso ni aplazamiento
  # al presentar: recargo del art. 27 y, además, recargos del período ejecutivo (art. 27.3).
  definition result.presented_after_statutory_deadline equals true
  definition result.prior_administrative_requirement equals false
  definition result.paid_or_requested_deferral_at_presentation equals false
  assertion result.late_filing_surcharge_applies = true
  assertion result.enforcement_period_surcharges_also_chargeable = true
```

```catala
#[test]
declaration scope Test_Late_filing_applicability_paid_at_presentation:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability

scope Test_Late_filing_applicability_paid_at_presentation:
  # Art. 27.3: si al tiempo de la presentación se ingresó o se solicitó aplazamiento, fraccionamiento
  # o compensación, el recargo del art. 27 sigue siendo exigible pero no se añaden los del período
  # ejecutivo sobre la autoliquidación.
  definition result.presented_after_statutory_deadline equals true
  definition result.prior_administrative_requirement equals false
  definition result.paid_or_requested_deferral_at_presentation equals true
  assertion result.late_filing_surcharge_applies = true
  assertion result.enforcement_period_surcharges_also_chargeable = false
```

```catala
#[test]
declaration scope Test_Late_filing_applicability_prior_requirement:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability

scope Test_Late_filing_applicability_prior_requirement:
  # Art. 27.1, párrafo segundo: con requerimiento previo no hay recargo del art. 27 (el régimen es el
  # del art. 26.2.b), ni recargos del período ejecutivo por esta vía.
  definition result.presented_after_statutory_deadline equals true
  definition result.prior_administrative_requirement equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  assertion result.late_filing_surcharge_applies = false
  assertion result.enforcement_period_surcharges_also_chargeable = false
```

```catala
#[test]
declaration scope Test_Late_filing_applicability_on_time:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability

scope Test_Late_filing_applicability_on_time:
  # Art. 27.1: sin retraso no hay prestación accesoria, aunque falte el ingreso al presentar.
  definition result.presented_after_statutory_deadline equals false
  definition result.prior_administrative_requirement equals false
  definition result.paid_or_requested_deferral_at_presentation equals false
  assertion result.late_filing_surcharge_applies = false
  assertion result.enforcement_period_surcharges_also_chargeable = false
```

## Artículo 27.2, párrafo primero — 1 por ciento más 1 por ciento por cada mes completo

```catala
#[test]
declaration scope Test_Late_filing_surcharge_month_0:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_month_0:
  # Frontera inferior del mes completo: 0 meses de retraso, 1 por ciento exacto sobre $1,000.00.
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2026-02-28|
  definition result.complete_months_of_delay equals 0
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.01
  assertion result.late_filing_surcharge = $10.00
  assertion result.interest_excluded_by_surcharge = true
```

```catala
#[test]
declaration scope Test_Late_filing_surcharge_month_1:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_month_1:
  # u del 1 por ciento por mes completo: un mes completo suma otro 1 por ciento (2 por ciento).
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2026-02-28|
  definition result.complete_months_of_delay equals 1
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.02
  assertion result.late_filing_surcharge = $20.00
```

```catala
#[test]
declaration scope Test_Late_filing_surcharge_month_2:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_month_2:
  # u+1 del 1 por ciento por mes completo: dos meses completos, 3 por ciento.
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2026-03-31|
  definition result.complete_months_of_delay equals 2
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.late_filing_surcharge = $30.00
```

```catala
#[test]
declaration scope Test_Late_filing_surcharge_cent_1_percent:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_cent_1_percent:
  # 1 por ciento sobre un importe de un céntimo: el céntimo del recargo es $0.01.
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2026-02-01|
  definition result.complete_months_of_delay equals 0
  definition result.amount_to_be_paid equals $1.00
  assertion result.late_filing_surcharge = $0.01
```

```catala
#[test]
declaration scope Test_Late_filing_surcharge_base_0:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_base_0:
  # Suelo $0 del recargo: base cero, sin importe a ingresar.
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2026-02-28|
  definition result.complete_months_of_delay equals 3
  definition result.amount_to_be_paid equals $0.00
  assertion result.late_filing_surcharge = $0.00
```

```catala
#[test]
declaration scope Test_Late_filing_surcharge_base_0_01:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_base_0_01:
  # Base de un céntimo al 15 por ciento: $0.0015 redondea a $0.00, no a un céntimo.
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2027-03-31|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $0.01
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $0.00
```

## Artículo 27.2, párrafo tercero — 12 meses y 15 por ciento

```catala
#[test]
declaration scope Test_Late_filing_surcharge_12_month_u_minus_1:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_12_month_u_minus_1:
  # u-1 del umbral de 12 meses: un día antes del duodécimo aniversario sigue la escala. Desde el
  # 31-01-2026 hasta el 30-01-2027 solo han corrido 11 meses completos, así que el tipo es
  # 1 por ciento + 11 por ciento = 12 por ciento (art. 27.2, párrafo primero).
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2027-01-30|
  definition result.complete_months_of_delay equals 11
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.12
  assertion result.late_filing_surcharge = $120.00
  assertion result.interest_excluded_by_surcharge = true
```

```catala
#[test]
declaration scope Test_Late_filing_surcharge_12_month_u:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_12_month_u:
  # u del umbral de 12 meses: el mismo día del duodécimo aniversario todavía aplica la escala
  # (ADR 018 §7.2), 1 por ciento + 12 por ciento = 13 por ciento.
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2027-01-31|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.13
  assertion result.late_filing_surcharge = $130.00
  assertion result.interest_excluded_by_surcharge = true
```

```catala
#[test]
declaration scope Test_Late_filing_surcharge_12_month_u_plus_1:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_12_month_u_plus_1:
  # u+1 del umbral de 12 meses: un día después rige el 15 por ciento, que ya no excluye los intereses.
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2027-02-01|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $150.00
  assertion result.interest_excluded_by_surcharge = false
```

```catala
#[test]
declaration scope Test_Late_filing_surcharge_12_month_leap_u:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_12_month_leap_u:
  # 29 de febrero bisiesto: los 12 meses vencen el 28 de febrero siguiente por Date.add_round_down
  # (art. 5.1 CC, ADR 001), y ese mismo día todavía aplica la escala.
  definition result.filing_deadline_date equals |2024-02-29|
  definition result.presentation_date equals |2025-02-28|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.13
  assertion result.late_filing_surcharge = $130.00
```

```catala
#[test]
declaration scope Test_Late_filing_surcharge_12_month_leap_u_plus_1:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_12_month_leap_u_plus_1:
  # 29 de febrero bisiesto, u+1: al día siguiente del 28 de febrero rige el 15 por ciento.
  definition result.filing_deadline_date equals |2024-02-29|
  definition result.presentation_date equals |2025-03-01|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $150.00
```

```catala
#[test]
declaration scope Test_Late_filing_surcharge_12_month_february_u:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_12_month_february_u:
  # Plazo que vence en 28 de febrero: los 12 meses caen en 28 de febrero del año siguiente.
  definition result.filing_deadline_date equals |2026-02-28|
  definition result.presentation_date equals |2027-02-28|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.13
  assertion result.late_filing_surcharge = $130.00
```

```catala
#[test]
declaration scope Test_Late_filing_surcharge_15_percent_with_cents:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_Late_filing_surcharge_15_percent_with_cents:
  # 15 por ciento sobre un importe con céntimos: un solo producto y un solo redondeo (ADR 003 §3.d).
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2027-02-01|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $1,234.56
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $185.18
```

## Artículo 27.2, párrafo cuarto — intereses de las liquidaciones extemporáneas

```catala
#[test]
declaration scope Test_Late_filing_interest_start_end_of_month:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeInterest

scope Test_Late_filing_interest_start_end_of_month:
  # Art. 27.2, párrafo tercero: los intereses empiezan el día siguiente al término de los 12 meses.
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.liquidation_derived_from_late_declaration equals true
  assertion result.late_filing_interest_start_date = |2027-02-01|
  assertion result.interest_waived_from_presentation_to_voluntary_period_end = true
```

```catala
#[test]
declaration scope Test_Late_filing_interest_start_leap_day:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeInterest

scope Test_Late_filing_interest_start_leap_day:
  # 29 de febrero bisiesto: el término de los 12 meses es el 28 de febrero y los intereses empiezan
  # el 1 de marzo.
  definition result.filing_deadline_date equals |2024-02-29|
  definition result.liquidation_derived_from_late_declaration equals true
  assertion result.late_filing_interest_start_date = |2025-03-01|
```

```catala
#[test]
declaration scope Test_Late_filing_interest_not_derived_from_late_declaration:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeInterest

scope Test_Late_filing_interest_not_derived_from_late_declaration:
  # Art. 27.2, párrafo cuarto: el tramo no exigido solo alcanza a las liquidaciones derivadas de
  # declaraciones presentadas fuera de plazo sin requerimiento previo.
  definition result.filing_deadline_date equals |2026-12-31|
  definition result.liquidation_derived_from_late_declaration equals false
  assertion result.late_filing_interest_start_date = |2028-01-01|
  assertion result.interest_waived_from_presentation_to_voluntary_period_end = false
```

## Artículo 27.2, letra a) — plazo de seis meses para la supresión del recargo

```catala
#[test]
declaration scope Test_Late_filing_waiver_6_month_u_minus_1:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_Late_filing_waiver_6_month_u_minus_1:
  # u-1 del umbral de seis meses: presentación un día antes del vencimiento, dentro del plazo.
  definition result.administration_notice_date equals |2026-01-31|
  definition result.presentation_date equals |2026-07-30|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = true
```

```catala
#[test]
declaration scope Test_Late_filing_waiver_6_month_u:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_Late_filing_waiver_6_month_u:
  # u del umbral de seis meses: el día de vencimiento (31 de julio, último día de mes) todavía está
  # dentro del plazo «de seis meses a contar desde el día siguiente» a la notificación.
  definition result.administration_notice_date equals |2026-01-31|
  definition result.presentation_date equals |2026-07-31|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = true
```

```catala
#[test]
declaration scope Test_Late_filing_waiver_6_month_u_plus_1:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_Late_filing_waiver_6_month_u_plus_1:
  # u+1 del umbral de seis meses: un día después del vencimiento se incumple la letra a) y el recargo
  # se exige sin más requisito que la notificación (art. 27.2, párrafo séptimo).
  definition result.administration_notice_date equals |2026-01-31|
  definition result.presentation_date equals |2026-08-01|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = false
```

```catala
#[test]
declaration scope Test_Late_filing_waiver_6_month_end_of_month:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_Late_filing_waiver_6_month_end_of_month:
  # Notificación en 31 de agosto: los seis meses vencen el 28 de febrero siguiente por
  # Date.add_round_down, y ese día todavía se está dentro del plazo.
  definition result.administration_notice_date equals |2026-08-31|
  definition result.presentation_date equals |2027-02-28|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = true
```

```catala
#[test]
declaration scope Test_Late_filing_waiver_letter_b_not_met:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_Late_filing_waiver_letter_b_not_met:
  # Art. 27.2.b: sin completo reconocimiento y pago no hay supresión, aunque el plazo esté abierto.
  definition result.administration_notice_date equals |2026-01-31|
  definition result.presentation_date equals |2026-07-31|
  definition result.full_acknowledgement_and_payment equals false
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = false
```

```catala
#[test]
declaration scope Test_Late_filing_waiver_letter_c_not_met:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_Late_filing_waiver_letter_c_not_met:
  # Art. 27.2.c: una solicitud de rectificación o un recurso contra la liquidación excluyen la
  # supresión.
  definition result.administration_notice_date equals |2026-01-31|
  definition result.presentation_date equals |2026-07-31|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals true
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = false
```

```catala
#[test]
declaration scope Test_Late_filing_waiver_letter_d_not_met:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_Late_filing_waiver_letter_d_not_met:
  # Art. 27.2.d: si de la regularización de la Administración deriva una sanción no hay supresión.
  definition result.administration_notice_date equals |2026-01-31|
  definition result.presentation_date equals |2026-07-31|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals true
  assertion result.surcharge_waiver_applies = false
```

## Artículo 27.5 — reducción del 25 por ciento

```catala
#[test]
declaration scope Test_Late_filing_reduction_25_percent:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_Late_filing_reduction_25_percent:
  # Art. 27.5: recargo de $100.00 ingresado en su plazo y deuda ingresada en el suyo: 25 por ciento
  # de reducción y $75.00 de recargo exigible.
  definition result.surcharge_amount equals $100.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $25.00
  assertion result.reduced_surcharge_amount = $75.00
```

```catala
#[test]
declaration scope Test_Late_filing_reduction_guaranteed_instalment:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_Late_filing_reduction_guaranteed_instalment:
  # Art. 27.5, vía alternativa: la deuda se ingresa en los plazos de un aplazamiento concedido con
  # aval o certificado de seguro de caución en lugar de en el plazo del art. 62.2.
  definition result.surcharge_amount equals $400.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals true
  assertion result.surcharge_reduction_amount = $100.00
  assertion result.reduced_surcharge_amount = $300.00
```

```catala
#[test]
declaration scope Test_Late_filing_reduction_surcharge_not_paid:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_Late_filing_reduction_surcharge_not_paid:
  # Art. 27.5: sin ingreso del recargo restante en el plazo del art. 62.2 no hay reducción, aunque la
  # deuda principal esté ingresada.
  definition result.surcharge_amount equals $100.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = false
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $100.00
```

```catala
#[test]
declaration scope Test_Late_filing_reduction_tax_debt_unpaid:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_Late_filing_reduction_tax_debt_unpaid:
  # Art. 27.5: el recargo ingresado en plazo no basta si la deuda de la autoliquidación no se ingresó
  # ni hay aplazamiento garantizado cumplido.
  definition result.surcharge_amount equals $100.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = false
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $100.00
```

```catala
#[test]
declaration scope Test_Late_filing_reduction_surcharge_0:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_Late_filing_reduction_surcharge_0:
  # Suelo $0: recargo de cero con los requisitos cumplidos.
  definition result.surcharge_amount equals $0.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_Late_filing_reduction_surcharge_0_01:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_Late_filing_reduction_surcharge_0_01:
  # u+0.01 del suelo: el 25 por ciento de un céntimo ($0.0025) redondea a $0.00 y el recargo entero
  # sigue siendo exigible.
  definition result.surcharge_amount equals $0.01
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $0.01
```

```catala
#[test]
declaration scope Test_Late_filing_reduction_rounding_up:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_Late_filing_reduction_rounding_up:
  # 25 por ciento de $0.03 = $0.0075, que redondea alejándose de cero a $0.01 (ADR 003 §3.d): una
  # sola conversión a `money` y la resta sobre importes legales.
  definition result.surcharge_amount equals $0.03
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals true
  assertion result.surcharge_reduction_amount = $0.01
  assertion result.reduced_surcharge_amount = $0.02
```

```catala
#[test]
declaration scope Test_Late_filing_reduction_exact_cents:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_Late_filing_reduction_exact_cents:
  # 25 por ciento de $4.00 = $1.00 exacto: sin redondeo en el céntimo.
  definition result.surcharge_amount equals $4.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.surcharge_reduction_amount = $1.00
  assertion result.reduced_surcharge_amount = $3.00
```
