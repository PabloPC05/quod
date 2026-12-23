> Using Iva_refund

# Tests (Oracle) — W4-IVA-13 Devolución del saldo a favor: supuestos generales y plazo de la Administración

Oracle ciego. Los resultados se han calculado desde la spec congelada del ticket y el texto literal
del art. 115 LIVA, sin consultar la implementación ni el test del Coder.

## 1. Saldo a favor: umbral $0

El art. 115.uno permite solicitar la devolución del saldo existente a 31 de diciembre; el dos
permite a quienes están en el art. 116 solicitarlo al término de cada período. Con opción mensual
verdadera, el importe del período se solicita; con opción falsa se atiende al saldo anual.

```catala
#[test]
declaration scope Test_W4IVA13_period_zero:
  output result scope Iva_refund.IvaRefundOfCreditBalance

scope Test_W4IVA13_period_zero:
  definition result.credit_balance_at_period_end equals $0.00
  definition result.credit_balance_at_year_end equals $0.00
  definition result.taxpayer_opts_for_monthly_refund equals true
  assertion result.refundable_amount = $0.00
  assertion result.refund_request_available = false
  assertion result.period_of_liquidation_is_monthly = true
```

```catala
#[test]
declaration scope Test_W4IVA13_period_positive_cent:
  output result scope Iva_refund.IvaRefundOfCreditBalance

scope Test_W4IVA13_period_positive_cent:
  definition result.credit_balance_at_period_end equals $0.01
  definition result.credit_balance_at_year_end equals $0.00
  definition result.taxpayer_opts_for_monthly_refund equals true
  assertion result.refundable_amount = $0.01
  assertion result.refund_request_available = true
  assertion result.period_of_liquidation_is_monthly = true
```

```catala
#[test]
declaration scope Test_W4IVA13_year_positive_cent:
  output result scope Iva_refund.IvaRefundOfCreditBalance

scope Test_W4IVA13_year_positive_cent:
  definition result.credit_balance_at_period_end equals $0.00
  definition result.credit_balance_at_year_end equals $0.01
  definition result.taxpayer_opts_for_monthly_refund equals false
  assertion result.refundable_amount = $0.01
  assertion result.refund_request_available = true
  assertion result.period_of_liquidation_is_monthly = false
```

```catala
#[test]
declaration scope Test_W4IVA13_negative_balance:
  output result scope Iva_refund.IvaRefundOfCreditBalance

scope Test_W4IVA13_negative_balance:
  definition result.credit_balance_at_period_end equals -$0.01
  definition result.credit_balance_at_year_end equals -$0.01
  definition result.taxpayer_opts_for_monthly_refund equals true
  assertion result.refundable_amount = $0.00
  assertion result.refund_request_available = false
  assertion result.period_of_liquidation_is_monthly = true
```

El saldo negativo se incluye como clase de entrada exigida, pero el art. 115 solo reconoce un
«saldo a su favor». El texto no concede devolución para un saldo negativo: se espera una devolución de $0.00 y que no esté disponible para solicitar: un saldo en contra no
es un «saldo a su favor».

## 2. Plazo de seis meses y fechas de borde

Para presentación dentro de plazo, seis meses se cuentan desde el vencimiento del plazo de
presentación. Para presentación tardía se cuentan desde la fecha de presentación. En los cuatro
casos la autoliquidación se presentó dentro del plazo y este terminó el 31 de mayo de 2026; por
tanto el plazo termina el 30 de noviembre de 2026 (fecha a fecha, con ajuste al último día cuando
no existe el día equivalente). Sin orden de pago o con orden posterior al término, el interés
empieza el día siguiente: 1 de diciembre de 2026.

```catala
#[test]
declaration scope Test_W4IVA13_deadline_day_before:
  output result scope Iva_refund.IvaRefundAdministrationDeadline

scope Test_W4IVA13_deadline_day_before:
  definition result.self_assessment_filing_date equals |2026-05-01|
  definition result.self_assessment_filing_deadline_end_date equals |2026-05-31|
  definition result.filing_presented_within_the_deadline equals true
  definition result.payment_order_date equals
    Present content
      |2026-11-29|
  assertion result.provisional_assessment_deadline = |2026-11-30|
  assertion result.automatic_refund_applies = false
  assertion result.late_payment_interest_accrual_start_date = |2026-12-01|
```

```catala
#[test]
declaration scope Test_W4IVA13_deadline_exact:
  output result scope Iva_refund.IvaRefundAdministrationDeadline

scope Test_W4IVA13_deadline_exact:
  definition result.self_assessment_filing_date equals |2026-05-01|
  definition result.self_assessment_filing_deadline_end_date equals |2026-05-31|
  definition result.filing_presented_within_the_deadline equals true
  definition result.payment_order_date equals
    Present content
      |2026-11-30|
  assertion result.provisional_assessment_deadline = |2026-11-30|
  assertion result.automatic_refund_applies = false
  assertion result.late_payment_interest_accrual_start_date = |2026-12-01|
```

```catala
#[test]
declaration scope Test_W4IVA13_deadline_day_after:
  output result scope Iva_refund.IvaRefundAdministrationDeadline

scope Test_W4IVA13_deadline_day_after:
  definition result.self_assessment_filing_date equals |2026-05-01|
  definition result.self_assessment_filing_deadline_end_date equals |2026-05-31|
  definition result.filing_presented_within_the_deadline equals true
  definition result.payment_order_date equals
    Present content
      |2026-12-01|
  assertion result.provisional_assessment_deadline = |2026-11-30|
  assertion result.automatic_refund_applies = true
  assertion result.late_payment_interest_accrual_start_date = |2026-12-01|
```

```catala
#[test]
declaration scope Test_W4IVA13_late_filing_anchor:
  output result scope Iva_refund.IvaRefundAdministrationDeadline

scope Test_W4IVA13_late_filing_anchor:
  definition result.self_assessment_filing_date equals |2026-06-02|
  definition result.self_assessment_filing_deadline_end_date equals |2026-05-31|
  definition result.filing_presented_within_the_deadline equals false
  definition result.payment_order_date equals
    Present content
      |2026-12-02|
  assertion result.provisional_assessment_deadline = |2026-12-02|
  assertion result.automatic_refund_applies = false
  assertion result.late_payment_interest_accrual_start_date = |2026-12-03|
```
