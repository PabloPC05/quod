> Module Iva_refund
> Using Fiscal_types

# W4-IVA-13 — Devolución del saldo a favor: supuestos generales y plazo de la Administración

Texto literal de la Ley 37/1992 (LIVA), copiado de la instantánea fijada en `sources/MANIFEST.json`. La regla se implementa en los scopes declarados por la catala-metadata congelada.

###### Artículo 115. Supuestos generales de devolución.

Uno. Los sujetos pasivos que no hayan podido hacer efectivas las deducciones originadas en un período de liquidación por el procedimiento previsto en el artículo 99 de esta Ley, por exceder la cuantía de las mismas de la de las cuotas devengadas, tendrán derecho a solicitar la devolución del saldo a su favor existente a 31 de diciembre de cada año en la autoliquidación correspondiente al último período de liquidación de dicho año.

Dos. No obstante, tendrán derecho a solicitar la devolución del saldo a su favor existente al término de cada período de liquidación los sujetos pasivos a que se refiere el artículo 116 de esta Ley.

Tres. En los supuestos a que se refieren este artículo y el siguiente, la Administración procederá, en su caso, a practicar liquidación provisional dentro de los seis meses siguientes al término del plazo previsto para la presentación de la autoliquidación en que se solicite la devolución del Impuesto. No obstante, cuando la citada autoliquidación se hubiera presentado fuera de este plazo, los seis meses se computarán desde la fecha de su presentación.

Cuando de la autoliquidación o, en su caso, de la liquidación provisional resulte cantidad a devolver, la Administración tributaria procederá a su devolución de oficio, sin perjuicio de la práctica de las ulteriores liquidaciones provisionales o definitivas, que procedan.

El procedimiento de devolución será el previsto en los artículos 124 a 127, ambos inclusive, de la Ley 58/2003, de 17 de diciembre, General Tributaria, y en su normativa de desarrollo.

Si la liquidación provisional no se hubiera practicado en el plazo establecido en el primer párrafo de este apartado, la Administración tributaria procederá a devolver de oficio el importe total de la cantidad solicitada, sin perjuicio de la práctica de las liquidaciones provisionales o definitivas ulteriores que pudieran resultar procedentes.

Transcurrido el plazo establecido en el primer párrafo de este apartado sin que se haya ordenado el pago de la devolución por causa imputable a la Administración tributaria, se aplicará a la cantidad pendiente de devolución el interés de demora a que se refiere el artículo 26.6 de la Ley General Tributaria, desde el día siguiente al de la finalización de dicho plazo y hasta la fecha del ordenamiento de su pago, sin necesidad de que el sujeto pasivo así lo reclame.

Reglamentariamente se determinarán el procedimiento y la forma de pago de la devolución de oficio a que se refiere el presente apartado.

```catala-metadata
declaration scope IvaRefundOfCreditBalance:
  # Art. 115.uno y 115.dos: devolución del saldo a favor al final del año o de
  # cada periodo de liquidación.
  input credit_balance_at_period_end content money
  input credit_balance_at_year_end content money
  input taxpayer_opts_for_monthly_refund content boolean
  output refundable_amount content money
  output refund_request_available content boolean
  output period_of_liquidation_is_monthly content boolean

declaration scope IvaRefundAdministrationDeadline:
  # Art. 115.tres: plazo de seis meses para la liquidación provisional y
  # devengo del interés de demora.
  input self_assessment_filing_date content date
  input self_assessment_filing_deadline_end_date content date
  input filing_presented_within_the_deadline content boolean
  input payment_order_date content optional of date
  internal six_month_period_start content date
  internal six_month_period_end content date
  output provisional_assessment_deadline content date
  output automatic_refund_applies content boolean
  output late_payment_interest_accrual_start_date content date
```

```catala
scope IvaRefundOfCreditBalance:
  # Art. 115.uno: devolución al cierre del año; art. 115.dos: cada periodo para sujetos autorizados.
  definition refundable_amount equals
    if taxpayer_opts_for_monthly_refund then Money.max of $0, credit_balance_at_period_end
    else Money.max of $0, credit_balance_at_year_end

  definition refund_request_available equals refundable_amount > $0

  definition period_of_liquidation_is_monthly equals taxpayer_opts_for_monthly_refund

scope IvaRefundAdministrationDeadline:
  # Art. 115.tres: plazo desde el final del plazo de presentación, o desde presentación tardía.
  definition six_month_period_start equals
    if filing_presented_within_the_deadline then self_assessment_filing_deadline_end_date
    else self_assessment_filing_date

  definition six_month_period_end equals
    Date.add_round_down of six_month_period_start, 6 month

  definition provisional_assessment_deadline equals six_month_period_end

  # Si no se ordenó el pago al vencer el plazo, corresponde devolución de oficio del total.
  definition automatic_refund_applies equals
    match payment_order_date with pattern
    -- Absent: true
    -- Present content order_date: order_date > provisional_assessment_deadline

  # Art. 115.tres, párrafo quinto: intereses desde el día siguiente al vencimiento.
  definition late_payment_interest_accrual_start_date equals
    Date.add_round_down of provisional_assessment_deadline, 1 day
```
