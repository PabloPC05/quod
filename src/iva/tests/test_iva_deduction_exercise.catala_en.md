> Using Iva_deduction_exercise

# Tests (Coder) — W4-IVA-08 Ejercicio del derecho a la deducción: plazo, caducidad y exceso

Fronteras de los cuatro *scopes* del módulo, con los cuatro puntos de `AGENTS.md` §3 en cada umbral
(`0` y su primer céntimo, `u - 0.01`, `u` y `u + 0.01`) y con las clases de entrada del ticket
(`boundary_dates` y `negative_money`, `edge_classes_strict: true`):

1. `IvaSupportedQuotaTiming` (art. 99.cuatro): la factura anterior y posterior al devengo, las dos
   fechas iguales, el 29 de febrero de un año bisiesto y el fin de mes, y la rama del art. 98.cuatro.
2. `IvaDestinationRectification` (art. 99.dos): destino alterado sin destrucción, con destrucción no
   imputable y sin alteración.
3. `IvaDeductionExerciseDeadline` (art. 99.tres y art. 100): el vencimiento de los cuatro años desde
   el nacimiento del derecho en `u - 1 día`, `u` y `u + 1 día` —con el día exacto todavía vivo y el
   siguiente ya caducado—, el 29 de febrero del año bisiesto de destino, la rama de la controversia
   resuelta y el concurso, cuya rectificación mide el mismo término desde el nacimiento del derecho y
   no desde el fin del período cuya declaración se rectifica.
4. `IvaExcessCompensation` (art. 99.cinco): el exceso en `$0.00` y `$0.01`, el importe compensado en
   `u - 0.01`, `u` y `u + 0.01` del exceso, el plazo en el día exacto del vencimiento y el día
   siguiente, la opción por la devolución y el exceso negativo.

**Todos los datos son sintéticos.** Las cuotas y los importes son cifras de prueba; no hay ningún
dato de personas ni ningún importe tomado de una declaración real. El módulo no contiene tipos de
IVA: los del art. 90 y 91 de la LIVA los aplican `W4-IVA-01` y `W4-IVA-04` antes de llegar aquí.

## 1. Momento en que la cuota se entiende soportada (art. 99.cuatro)

```catala
#[test]
declaration scope Test_Timing_Invoice_Before_Accrual:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Timing_Invoice_Before_Accrual:
  # Art. 99.cuatro, párrafo segundo: la factura se recibe el 15 de marzo y el devengo es posterior
  # (31 de marzo), así que la cuota se entiende soportada al devengarse. Fecha de fin de mes
  # (clase `boundary_dates`).
  definition result.invoice_receipt_date equals |2026-03-15|
  definition result.operation_accrual_date equals |2026-03-31|
  definition result.accrual_rule_under_article_98_four equals false
  definition result.deduction_right_accrual_date equals |2026-04-01|
  assertion result.quota_supported_date = |2026-03-31|
```

```catala
#[test]
declaration scope Test_Timing_Invoice_After_Accrual:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Timing_Invoice_After_Accrual:
  # Art. 99.cuatro, párrafo primero: con la factura posterior al devengo, la cuota se entiende
  # soportada al recibirla.
  definition result.invoice_receipt_date equals |2026-04-30|
  definition result.operation_accrual_date equals |2026-03-31|
  definition result.accrual_rule_under_article_98_four equals false
  definition result.deduction_right_accrual_date equals |2026-05-01|
  assertion result.quota_supported_date = |2026-04-30|
```

```catala
#[test]
declaration scope Test_Timing_Same_Date:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Timing_Same_Date:
  # Art. 99.cuatro: con las dos fechas iguales no hay devengo posterior al de la recepción, y la
  # fecha es la de la factura.
  definition result.invoice_receipt_date equals |2026-02-28|
  definition result.operation_accrual_date equals |2026-02-28|
  definition result.accrual_rule_under_article_98_four equals false
  definition result.deduction_right_accrual_date equals |2026-02-28|
  assertion result.quota_supported_date = |2026-02-28|
```

```catala
#[test]
declaration scope Test_Timing_Leap_Day:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Timing_Leap_Day:
  # Clase `boundary_dates`: 29 de febrero de un año bisiesto en las dos fechas.
  definition result.invoice_receipt_date equals |2024-02-29|
  definition result.operation_accrual_date equals |2024-02-29|
  definition result.accrual_rule_under_article_98_four equals false
  definition result.deduction_right_accrual_date equals |2024-03-01|
  assertion result.quota_supported_date = |2024-02-29|
```

```catala
#[test]
declaration scope Test_Timing_Article_98_Four:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Timing_Article_98_Four:
  # Art. 99.cuatro, párrafo tercero: en el supuesto del art. 98.cuatro las cuotas «se entenderán
  # soportadas en el momento en que nazca el derecho a la deducción», y no en la fecha del devengo
  # posterior ni en la de la factura.
  definition result.invoice_receipt_date equals |2026-05-31|
  definition result.operation_accrual_date equals |2026-06-30|
  definition result.accrual_rule_under_article_98_four equals true
  definition result.deduction_right_accrual_date equals |2026-07-01|
  assertion result.quota_supported_date = |2026-07-01|
```

## 2. Rectificación por alteración del destino previsible (art. 99.dos)

```catala
#[test]
declaration scope Test_Rectification_Destination_Changed:
  output result scope Iva_deduction_exercise.IvaDestinationRectification

scope Test_Rectification_Destination_Changed:
  # Art. 99.dos, párrafo primero: la deducción se hace por el destino previsible y se rectifica si
  # ese destino se altera.
  definition result.intended_destination_changed equals true
  definition result.destruction_or_loss_not_attributable_to_taxpayer equals false
  assertion result.rectification_required = true
```

```catala
#[test]
declaration scope Test_Rectification_Destruction_Not_Attributable:
  output result scope Iva_deduction_exercise.IvaDestinationRectification

scope Test_Rectification_Destruction_Not_Attributable:
  # Art. 99.dos, párrafo segundo: en la destrucción o pérdida por causa no imputable «no será
  # exigible la referida rectificación», aunque el destino se haya alterado.
  definition result.intended_destination_changed equals true
  definition result.destruction_or_loss_not_attributable_to_taxpayer equals true
  assertion result.rectification_required = false
```

```catala
#[test]
declaration scope Test_Rectification_No_Change:
  output result scope Iva_deduction_exercise.IvaDestinationRectification

scope Test_Rectification_No_Change:
  # Art. 99.dos: sin alteración del destino no hay nada que rectificar.
  definition result.intended_destination_changed equals false
  definition result.destruction_or_loss_not_attributable_to_taxpayer equals false
  assertion result.rectification_required = false
```

## 3. Plazo de cuatro años y caducidad (art. 99.tres y art. 100)

```catala
#[test]
declaration scope Test_Deadline_Day_Before_Expiry:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Deadline_Day_Before_Expiry:
  # Art. 99.tres, párrafo primero: derecho nacido el 30 de junio de 2022, vencimiento el 30 de junio
  # de 2026. El día anterior al vencimiento el derecho está vivo. Frontera `u - 1 día`.
  definition result.deduction_right_accrual_date equals |2022-06-30|
  definition result.deduction_exercise_date equals |2026-06-29|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2022-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2026-06-30|
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Deadline_At_Expiry:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Deadline_At_Expiry:
  # Art. 99.tres, párrafo primero: «siempre que no hubiera transcurrido el plazo de cuatro años». En
  # el día exacto del vencimiento el plazo no ha transcurrido y el derecho todavía se ejercita.
  # Frontera `u`.
  definition result.deduction_right_accrual_date equals |2022-06-30|
  definition result.deduction_exercise_date equals |2026-06-30|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2022-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2026-06-30|
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Deadline_Day_After_Expiry:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Deadline_Day_After_Expiry:
  # Art. 99.tres y art. 100: el día siguiente al vencimiento el plazo ha transcurrido y el derecho
  # caduca. Frontera `u + 1 día`.
  definition result.deduction_right_accrual_date equals |2022-06-30|
  definition result.deduction_exercise_date equals |2026-07-01|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2022-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2026-06-30|
  assertion result.deduction_right_has_lapsed = true
```

```catala
#[test]
declaration scope Test_Deadline_Leap_Day_Accrual:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Deadline_Leap_Day_Accrual:
  # Clase `boundary_dates`: derecho nacido el 29 de febrero de un año bisiesto. El vencimiento de
  # cuatro años es el 29 de febrero de 2028, que también existe; el día exacto sigue vivo.
  definition result.deduction_right_accrual_date equals |2024-02-29|
  definition result.deduction_exercise_date equals |2028-02-29|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2024-02-29|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Deadline_Year_End_Accrual:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Deadline_Year_End_Accrual:
  # Clase `boundary_dates`: nacimiento del derecho el 31 de diciembre; el vencimiento es el 31 de
  # diciembre de 2026 y el día anterior está vivo.
  definition result.deduction_right_accrual_date equals |2022-12-31|
  definition result.deduction_exercise_date equals |2026-12-30|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2022-12-31|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2026-12-31|
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Deadline_Dispute_Resolved:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Deadline_Dispute_Resolved:
  # Art. 100, párrafo segundo: con controversia resuelta el derecho «caducará cuando hubiesen
  # transcurrido cuatro años desde la fecha en que la resolución o sentencia sean firmes», y no desde
  # el nacimiento del derecho. Aquí la firmeza llega después de agotado el plazo general y lo
  # desplaza: el 31 de diciembre de 2029 el derecho sigue vivo.
  definition result.deduction_right_accrual_date equals |2022-06-30|
  definition result.deduction_exercise_date equals |2026-12-31|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2022-06-30|
  definition result.dispute_final_resolution_date equals Present content |2025-12-31|
  assertion result.deduction_exercise_deadline = |2029-12-31|
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Deadline_Dispute_Resolved_After_Expiry:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Deadline_Dispute_Resolved_After_Expiry:
  # Art. 100, párrafo segundo: el día siguiente al cuarto año de la firmeza el derecho caduca.
  definition result.deduction_right_accrual_date equals |2022-06-30|
  definition result.deduction_exercise_date equals |2030-01-01|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2022-06-30|
  definition result.dispute_final_resolution_date equals Present content |2025-12-31|
  assertion result.deduction_exercise_deadline = |2029-12-31|
  assertion result.deduction_right_has_lapsed = true
```

```catala
#[test]
declaration scope Test_Deadline_Insolvency_Rectification_Available:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Deadline_Insolvency_Rectification_Available:
  # Art. 99.tres, párrafos segundo y tercero: en el concurso la rectificación de la declaración del
  # período en que se soportaron las cuotas está disponible «siempre que no hubiera transcurrido el
  # plazo de cuatro años, contados a partir del nacimiento del derecho a la deducción de tales
  # cuotas»: derecho nacido el 30 de junio de 2022, vencimiento el 30 de junio de 2026, y el ejercicio
  # el 31 de mayo de 2026 cae dentro.
  definition result.deduction_right_accrual_date equals |2022-06-30|
  definition result.deduction_exercise_date equals |2026-05-31|
  definition result.insolvency_declared equals true
  definition result.insolvency_period_end_date equals |2023-12-31|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_period_rectification_available = true
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Deadline_Insolvency_Rectification_At_Expiry:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Deadline_Insolvency_Rectification_At_Expiry:
  # Art. 99.tres, párrafo tercero: el día exacto del vencimiento contado desde el nacimiento del
  # derecho la rectificación sigue disponible. Frontera `u` del término del párrafo tercero, que es el
  # mismo del párrafo primero: el fin del período cuya declaración se rectifica (31 de diciembre de
  # 2023) no es la fecha inicial que el precepto escribe.
  definition result.deduction_right_accrual_date equals |2022-06-30|
  definition result.deduction_exercise_date equals |2026-06-30|
  definition result.insolvency_declared equals true
  definition result.insolvency_period_end_date equals |2023-12-31|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_period_rectification_available = true
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Deadline_Insolvency_Rectification_Expired:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Deadline_Insolvency_Rectification_Expired:
  # Art. 99.tres, párrafo tercero: el día siguiente al vencimiento de los cuatro años desde el
  # nacimiento del derecho la rectificación ya no está disponible, aunque el período cuya declaración
  # se rectifica siguiera abierto hasta 2027. Frontera `u + 1 día`.
  definition result.deduction_right_accrual_date equals |2022-06-30|
  definition result.deduction_exercise_date equals |2026-07-01|
  definition result.insolvency_declared equals true
  definition result.insolvency_period_end_date equals |2023-12-31|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = true
```

```catala
#[test]
declaration scope Test_Deadline_Insolvency_Rectification_Ignores_Period_Horizon:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Deadline_Insolvency_Rectification_Ignores_Period_Horizon:
  # Art. 99.tres, párrafo tercero: el plazo son «cuatro años, contados a partir del nacimiento del
  # derecho a la deducción de tales cuotas», y no cuatro años desde el fin del período que se rectifica.
  # Las dos fechas se separan a propósito y dentro del dominio del llamador: el derecho nace el 30 de
  # junio de 2022 y la cuota se soporta en ese mismo período, que termina el 30 de septiembre de 2022
  # (`boundary_dates`), así que contar los cuatro años desde el fin del período daría el 30 de
  # septiembre de 2026 y no el 30 de junio de 2026. Ejercitada la rectificación el 1 de agosto de 2026,
  # la vía ya no cabe —el derecho general caducó el 30 de junio—, y contarla desde el fin del período la
  # alargaría tres meses más de lo que el precepto escribe.
  definition result.deduction_right_accrual_date equals |2022-06-30|
  definition result.deduction_exercise_date equals |2026-08-01|
  definition result.insolvency_declared equals true
  definition result.insolvency_period_end_date equals |2022-09-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = true
```

```catala
#[test]
declaration scope Test_Deadline_No_Insolvency_No_Rectification:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Deadline_No_Insolvency_No_Rectification:
  # Art. 99.tres, párrafo tercero: fuera del concurso no hay declaración que rectificar y la vía no
  # está abierta, aunque el derecho siga vivo.
  definition result.deduction_right_accrual_date equals |2022-06-30|
  definition result.deduction_exercise_date equals |2026-01-31|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2023-12-31|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

## 4. Exceso de cuotas deducibles y su compensación (art. 99.cinco)

```catala
#[test]
declaration scope Test_Excess_Zero:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Excess_Zero:
  # Art. 99.cinco, párrafo primero: solo hay exceso «cuando la cuantía de las deducciones procedentes
  # supere el importe de las cuotas devengadas». Con exceso de 0,00 no hay nada que compensar.
  definition result.excess_amount equals $0.00
  definition result.origin_period_filing_date equals |2022-03-31|
  definition result.compensation_claim_date equals |2026-03-31|
  definition result.compensated_amount equals $0.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2026-03-31|
  assertion result.compensation_available = true
  assertion result.compensation_applies = true
  assertion result.pending_excess_after_compensation = $0.00
```

```catala
#[test]
declaration scope Test_Excess_First_Cent:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Excess_First_Cent:
  # Primer céntimo de exceso: la compensación de 0,00 deja pendiente el céntimo entero.
  definition result.excess_amount equals $0.01
  definition result.origin_period_filing_date equals |2022-03-31|
  definition result.compensation_claim_date equals |2022-04-30|
  definition result.compensated_amount equals $0.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_applies = true
  assertion result.pending_excess_after_compensation = $0.01
```

```catala
#[test]
declaration scope Test_Excess_Compensated_Just_Below:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Excess_Compensated_Just_Below:
  # Frontera `u - 0.01` del exceso: se compensa 999,99 de un exceso de 1.000,00 y queda un céntimo
  # pendiente.
  definition result.excess_amount equals $1,000.00
  definition result.origin_period_filing_date equals |2022-03-31|
  definition result.compensation_claim_date equals |2022-04-30|
  definition result.compensated_amount equals $999.99
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_applies = true
  assertion result.pending_excess_after_compensation = $0.01
```

```catala
#[test]
declaration scope Test_Excess_Compensated_Exactly:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Excess_Compensated_Exactly:
  # Frontera `u` del exceso: compensado el exceso entero no queda pendiente.
  definition result.excess_amount equals $1,000.00
  definition result.origin_period_filing_date equals |2022-03-31|
  definition result.compensation_claim_date equals |2022-04-30|
  definition result.compensated_amount equals $1,000.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.pending_excess_after_compensation = $0.00
```

```catala
#[test]
declaration scope Test_Excess_Compensated_Above:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Excess_Compensated_Above:
  # Frontera `u + 0.01` del exceso: compensar más de lo que hay no deja un pendiente negativo; el
  # exceso no puede convertirse en un saldo de signo contrario.
  definition result.excess_amount equals $1,000.00
  definition result.origin_period_filing_date equals |2022-03-31|
  definition result.compensation_claim_date equals |2022-04-30|
  definition result.compensated_amount equals $1,000.01
  definition result.taxpayer_opts_for_refund equals false
  assertion result.pending_excess_after_compensation = $0.00
```

```catala
#[test]
declaration scope Test_Excess_Day_Before_Deadline:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Excess_Day_Before_Deadline:
  # Art. 99.cinco, párrafo primero: cuatro años desde la presentación de la declaración en que se
  # origina el exceso (31 de marzo de 2022), con el día anterior al vencimiento todavía en plazo.
  definition result.excess_amount equals $500.00
  definition result.origin_period_filing_date equals |2022-03-31|
  definition result.compensation_claim_date equals |2026-03-30|
  definition result.compensated_amount equals $500.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2026-03-31|
  assertion result.compensation_available = true
  assertion result.compensation_applies = true
```

```catala
#[test]
declaration scope Test_Excess_Day_After_Deadline:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Excess_Day_After_Deadline:
  # Art. 99.cinco, párrafo primero: «siempre que no hubiesen transcurrido cuatro años contados a
  # partir de la presentación de la declaración-liquidación en que se origine dicho exceso». El día
  # siguiente al vencimiento la compensación ya no está disponible; el precepto impide compensar, no
  # extingue el saldo, así que el exceso entero sigue pendiente y no se pone a cero.
  definition result.excess_amount equals $500.00
  definition result.origin_period_filing_date equals |2022-03-31|
  definition result.compensation_claim_date equals |2026-04-01|
  definition result.compensated_amount equals $500.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_available = false
  assertion result.compensation_applies = false
  assertion result.pending_excess_after_compensation = $500.00
```

```catala
#[test]
declaration scope Test_Excess_Refund_Option:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Excess_Refund_Option:
  # Art. 99.cinco, párrafo segundo: quien opta por la devolución «sin que en tal caso pueda efectuar
  # su compensación en declaraciones-liquidaciones posteriores», aunque el plazo esté vivo. La opción
  # no consume el saldo: lo que impide es compensarlo, así que el pendiente es el exceso entero.
  definition result.excess_amount equals $500.00
  definition result.origin_period_filing_date equals |2022-03-31|
  definition result.compensation_claim_date equals |2022-06-30|
  definition result.compensated_amount equals $500.00
  definition result.taxpayer_opts_for_refund equals true
  assertion result.compensation_available = true
  assertion result.compensation_applies = false
  assertion result.pending_excess_after_compensation = $500.00
```

```catala
#[test]
declaration scope Test_Excess_Negative:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Excess_Negative:
  # Clase `negative_money`: un exceso negativo no es un supuesto del art. 99.cinco, que exige que las
  # deducciones superen las cuotas devengadas. El dato es del llamador y el `scope` no lo convierte en
  # un saldo a favor ni lo acota en `$0.00` (ADR 003 §4.1): el pendiente conserva el signo que llegó.
  definition result.excess_amount equals -$100.00
  definition result.origin_period_filing_date equals |2022-03-31|
  definition result.compensation_claim_date equals |2022-06-30|
  definition result.compensated_amount equals $0.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_available = true
  assertion result.pending_excess_after_compensation = -$100.00
```
