> Using Iva_deduction_exercise

# Tests (Oracle) — W4-IVA-08 Ejercicio del derecho a la deducción: plazo de cuatro años, caducidad y compensación del exceso de cuotas

**Oracle ciego.** Las expectativas se calculan a mano desde la spec congelada en
`docs/wave4_backlog/iva_nucleo.json` y el texto literal fijado en
`sources/liva_37_1992/2026/BOE-A-1992-28740.md`. No se ha leído la implementación ni el test del Coder.

## Fuente y reglas

Arts. 99 y 100, líneas 4259–4308 de la fuente fijada (BOE-A-1992-28740, commit
`0867881142a53c353d9a33b19995bfa3eec1d349`). La cuota se entiende soportada en la recepción de la
factura, salvo devengo posterior o el supuesto del art. 98.cuatro. El cambio del destino previsible
exige rectificación, excepto destrucción o pérdida no imputable debidamente justificada. El derecho
se ejercita desde su nacimiento en el plazo de cuatro años; en concurso se usa el período de soporte
y se admite rectificar esa declaración dentro del mismo plazo. En controversia, el art. 100 cuenta
cuatro años desde la firmeza. El exceso se compensa dentro de cuatro años desde la presentación de
la liquidación de origen; si se elige devolución no cabe compensarlo después.

Los cuatro años vencen de fecha a fecha, aplicando `Date.add_round_down` si el día no existe. En la
fecha de aniversario el plazo aún no ha transcurrido; vence al pasar al día siguiente. Una cantidad
negativa es un dato fuera de dominio; conforme a ADR 003 §4.1 no se limita a cero si el precepto no
manda ese suelo, y la resta de saldo conserva el signo.

## Fechas de cuotas y rectificación

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Quota_Supported_Later_Accrual:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Oracle_IVA_W4IVA08_Quota_Supported_Later_Accrual:
  definition result.invoice_receipt_date equals |2024-03-10|
  definition result.operation_accrual_date equals |2024-04-02|
  definition result.accrual_rule_under_article_98_four equals false
  definition result.deduction_right_accrual_date equals |2024-04-02|
  assertion result.quota_supported_date = |2024-04-02|
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Quota_Supported_Article_98_Four:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Oracle_IVA_W4IVA08_Quota_Supported_Article_98_Four:
  definition result.invoice_receipt_date equals |2024-03-10|
  definition result.operation_accrual_date equals |2024-04-02|
  definition result.accrual_rule_under_article_98_four equals true
  definition result.deduction_right_accrual_date equals |2024-05-01|
  assertion result.quota_supported_date = |2024-05-01|
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Destination_Change_Requires_Rectification:
  output result scope Iva_deduction_exercise.IvaDestinationRectification

scope Test_Oracle_IVA_W4IVA08_Destination_Change_Requires_Rectification:
  definition result.intended_destination_changed equals true
  definition result.destruction_or_loss_not_attributable_to_taxpayer equals false
  assertion result.rectification_required = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Justified_NonAttributable_Loss:
  output result scope Iva_deduction_exercise.IvaDestinationRectification

scope Test_Oracle_IVA_W4IVA08_Justified_NonAttributable_Loss:
  definition result.intended_destination_changed equals true
  definition result.destruction_or_loss_not_attributable_to_taxpayer equals true
  assertion result.rectification_required = false
```

## Ejercicio y caducidad: cuatro años desde el nacimiento

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Exercise_Before_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_Exercise_Before_Deadline:
  definition result.deduction_right_accrual_date equals |2020-06-15|
  definition result.deduction_exercise_date equals |2024-06-14|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2020-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2024-06-15|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Exercise_On_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_Exercise_On_Deadline:
  definition result.deduction_right_accrual_date equals |2020-06-15|
  definition result.deduction_exercise_date equals |2024-06-15|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2020-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2024-06-15|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Exercise_After_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_Exercise_After_Deadline:
  definition result.deduction_right_accrual_date equals |2020-06-15|
  definition result.deduction_exercise_date equals |2024-06-16|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2020-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2024-06-15|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Leap_Day_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_Leap_Day_Deadline:
  # 2020-02-29 + 4 years = 2024-02-29 (date-to-date).
  definition result.deduction_right_accrual_date equals |2020-02-29|
  definition result.deduction_exercise_date equals |2024-02-29|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2020-03-31|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2024-02-29|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Insolvency_Deadline_Exceeded:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_Insolvency_Deadline_Exceeded:
  definition result.deduction_right_accrual_date equals |2020-01-20|
  definition result.deduction_exercise_date equals |2024-01-21|
  definition result.insolvency_declared equals true
  definition result.insolvency_period_end_date equals |2020-02-29|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2024-01-20|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = true
```

## Controversia: cuatro años desde firmeza

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Dispute_On_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_Dispute_On_Deadline:
  definition result.deduction_right_accrual_date equals |2018-01-01|
  definition result.deduction_exercise_date equals |2025-09-30|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2018-01-31|
  definition result.dispute_final_resolution_date equals Present content |2021-09-30|
  assertion result.deduction_exercise_deadline = |2025-09-30|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Dispute_After_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_Dispute_After_Deadline:
  definition result.deduction_right_accrual_date equals |2018-01-01|
  definition result.deduction_exercise_date equals |2025-10-01|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2018-01-31|
  definition result.dispute_final_resolution_date equals Present content |2021-09-30|
  assertion result.deduction_exercise_deadline = |2025-09-30|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = true
```

## Compensación: cuatro años desde la declaración de origen

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Compensation_Before_Deadline:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_Compensation_Before_Deadline:
  definition result.excess_amount equals $100.00
  definition result.origin_period_filing_date equals |2020-07-01|
  definition result.compensation_claim_date equals |2024-06-30|
  definition result.compensated_amount equals $30.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2024-07-01|
  assertion result.compensation_available = true
  assertion result.compensation_applies = true
  assertion result.pending_excess_after_compensation = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Compensation_On_Deadline:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_Compensation_On_Deadline:
  definition result.excess_amount equals $100.00
  definition result.origin_period_filing_date equals |2020-07-01|
  definition result.compensation_claim_date equals |2024-07-01|
  definition result.compensated_amount equals $100.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2024-07-01|
  assertion result.compensation_available = true
  assertion result.compensation_applies = true
  assertion result.pending_excess_after_compensation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Compensation_After_Deadline:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_Compensation_After_Deadline:
  definition result.excess_amount equals $100.00
  definition result.origin_period_filing_date equals |2020-07-01|
  definition result.compensation_claim_date equals |2024-07-02|
  definition result.compensated_amount equals $0.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2024-07-01|
  assertion result.compensation_available = false
  assertion result.compensation_applies = false
  assertion result.pending_excess_after_compensation = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Refund_Option_Precludes_Compensation:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_Refund_Option_Precludes_Compensation:
  definition result.excess_amount equals $100.00
  definition result.origin_period_filing_date equals |2023-01-01|
  definition result.compensation_claim_date equals |2023-06-30|
  definition result.compensated_amount equals $40.00
  definition result.taxpayer_opts_for_refund equals true
  assertion result.compensation_deadline = |2027-01-01|
  assertion result.compensation_available = true
  assertion result.compensation_applies = false
  assertion result.pending_excess_after_compensation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_Negative_Money:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_Negative_Money:
  # Dato fuera de dominio en el importe compensado: ADR 003 §4.1 no permite inventar un suelo.
  definition result.excess_amount equals $100.00
  definition result.origin_period_filing_date equals |2023-01-01|
  definition result.compensation_claim_date equals |2023-06-30|
  definition result.compensated_amount equals -$10.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2027-01-01|
  assertion result.compensation_available = true
  assertion result.compensation_applies = false
  assertion result.pending_excess_after_compensation = $100.00
```

## Umbral y edge classes

| Umbral | Casos |
| :--- | :--- |
| `4 años` desde nacimiento (art. 99.tres) | `Exercise_Before_Deadline`, `Exercise_On_Deadline`, `Exercise_After_Deadline` |
| `4 años` desde firmeza (art. 100) | `Dispute_On_Deadline`, `Dispute_After_Deadline` |
| `4 años` desde liquidación de origen (art. 99.cinco) | `Compensation_Before_Deadline`, `Compensation_On_Deadline`, `Compensation_After_Deadline` |
| `boundary_dates` | Fronteras anterior, en el umbral y posterior de los tres plazos; incluye 29 de febrero |
| `negative_money` | `Negative_Money`, resta de `$100.00 - (-$10.00) = $110.00` |
