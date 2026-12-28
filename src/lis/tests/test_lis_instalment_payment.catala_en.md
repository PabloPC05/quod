> Using Lis_instalment_payment

# Tests (Coder) — W4-IS-08 Pagos fraccionados del Modelo 202: modalidad de los arts. 40.2 y 40.3

Los casos contrastan literalmente el art. 40 fijado en el módulo. `$6,000,000.00` es un umbral
estricto («haya superado»); el 18 por ciento se aplica a la base del apartado 2; y la clave 17 del modelo 202
trunca los cinco séptimos del tipo a puntos enteros antes de redondear el producto monetario
(ADR 011, adenda al §8.1). Se incluye `-$0.01` para fijar la clase de entrada `negative_money`: el artículo no
contiene un suelo general de `$0` y el signo se conserva.

```catala
#[test]
declaration scope Test_W4IS08_Exempt_Entity:
  output result scope Lis_instalment_payment.LisInstalmentPaymentObligation

scope Test_W4IS08_Exempt_Entity:
  definition result.entity_under_article_29_4_or_5 equals true
  definition result.net_turnover_previous_twelve_months equals $6,000,000.01
  definition result.period_instalment_option_exercised equals true
  assertion result.instalment_payment_required = false
  assertion result.period_instalment_modality_compulsory = false
  assertion result.period_instalment_modality_applies = false

#[test]
declaration scope Test_W4IS08_Turnover_Zero:
  output result scope Lis_instalment_payment.LisInstalmentPaymentObligation

scope Test_W4IS08_Turnover_Zero:
  definition result.entity_under_article_29_4_or_5 equals false
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.period_instalment_option_exercised equals false
  assertion result.instalment_payment_required = true
  assertion result.period_instalment_modality_compulsory = false
  assertion result.period_instalment_modality_applies = false

#[test]
declaration scope Test_W4IS08_Turnover_One_Cent:
  output result scope Lis_instalment_payment.LisInstalmentPaymentObligation

scope Test_W4IS08_Turnover_One_Cent:
  definition result.entity_under_article_29_4_or_5 equals false
  definition result.net_turnover_previous_twelve_months equals $0.01
  definition result.period_instalment_option_exercised equals false
  assertion result.period_instalment_modality_compulsory = false
  assertion result.period_instalment_modality_applies = false

#[test]
declaration scope Test_W4IS08_Turnover_One_Cent_Below_Six_Million:
  output result scope Lis_instalment_payment.LisInstalmentPaymentObligation

scope Test_W4IS08_Turnover_One_Cent_Below_Six_Million:
  definition result.entity_under_article_29_4_or_5 equals false
  definition result.net_turnover_previous_twelve_months equals $5,999,999.99
  definition result.period_instalment_option_exercised equals false
  assertion result.period_instalment_modality_compulsory = false
  assertion result.period_instalment_modality_applies = false

#[test]
declaration scope Test_W4IS08_Turnover_Exactly_Six_Million:
  output result scope Lis_instalment_payment.LisInstalmentPaymentObligation

scope Test_W4IS08_Turnover_Exactly_Six_Million:
  definition result.entity_under_article_29_4_or_5 equals false
  definition result.net_turnover_previous_twelve_months equals $6,000,000.00
  definition result.period_instalment_option_exercised equals false
  assertion result.period_instalment_modality_compulsory = false
  assertion result.period_instalment_modality_applies = false

#[test]
declaration scope Test_W4IS08_Turnover_One_Cent_Above_Six_Million:
  output result scope Lis_instalment_payment.LisInstalmentPaymentObligation

scope Test_W4IS08_Turnover_One_Cent_Above_Six_Million:
  definition result.entity_under_article_29_4_or_5 equals false
  definition result.net_turnover_previous_twelve_months equals $6,000,000.01
  definition result.period_instalment_option_exercised equals false
  assertion result.period_instalment_modality_compulsory = true
  assertion result.period_instalment_modality_applies = true

#[test]
declaration scope Test_W4IS08_Option_At_Six_Million:
  output result scope Lis_instalment_payment.LisInstalmentPaymentObligation

scope Test_W4IS08_Option_At_Six_Million:
  definition result.entity_under_article_29_4_or_5 equals false
  definition result.net_turnover_previous_twelve_months equals $6,000,000.00
  definition result.period_instalment_option_exercised equals true
  assertion result.period_instalment_modality_compulsory = false
  assertion result.period_instalment_modality_applies = true

#[test]
declaration scope Test_W4IS08_Art40_2_Zero_Base:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment

scope Test_W4IS08_Art40_2_Zero_Base:
  definition result.prior_period_gross_tax equals $0.00
  definition result.prior_period_deductions_and_bonuses equals $0.00
  definition result.prior_period_withholdings_and_payments_on_account equals $0.00
  assertion result.instalment_payment_amount = $0.00

#[test]
declaration scope Test_W4IS08_Art40_2_One_Cent_Base:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment

scope Test_W4IS08_Art40_2_One_Cent_Base:
  definition result.prior_period_gross_tax equals $0.01
  definition result.prior_period_deductions_and_bonuses equals $0.00
  definition result.prior_period_withholdings_and_payments_on_account equals $0.00
  assertion result.instalment_payment_amount = $0.00

#[test]
declaration scope Test_W4IS08_Art40_2_18_Percent:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment

scope Test_W4IS08_Art40_2_18_Percent:
  definition result.prior_period_gross_tax equals $1,000.00
  definition result.prior_period_deductions_and_bonuses equals $0.00
  definition result.prior_period_withholdings_and_payments_on_account equals $0.00
  assertion result.instalment_payment_amount = $180.00

#[test]
declaration scope Test_W4IS08_Art40_2_Deductions_And_Withholdings:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment

scope Test_W4IS08_Art40_2_Deductions_And_Withholdings:
  definition result.prior_period_gross_tax equals $1,000.00
  definition result.prior_period_deductions_and_bonuses equals $100.00
  definition result.prior_period_withholdings_and_payments_on_account equals $50.00
  assertion result.instalment_payment_amount = $153.00

#[test]
declaration scope Test_W4IS08_Art40_2_Negative_Base:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment

scope Test_W4IS08_Art40_2_Negative_Base:
  definition result.prior_period_gross_tax equals $0.00
  definition result.prior_period_deductions_and_bonuses equals $0.00
  definition result.prior_period_withholdings_and_payments_on_account equals $1.00
  assertion result.instalment_payment_amount = -$0.18

#[test]
declaration scope Test_W4IS08_Art40_3_Zero_Base:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment

scope Test_W4IS08_Art40_3_Zero_Base:
  definition result.partial_period_taxable_base equals $0.00
  definition result.applicable_tax_rate equals 25%
  definition result.period_bonuses equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.prior_instalments_of_the_period equals $0.00
  assertion result.instalment_payment_amount = $0.00

#[test]
declaration scope Test_W4IS08_Art40_3_Five_Sevenths_At_25_Percent:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment

scope Test_W4IS08_Art40_3_Five_Sevenths_At_25_Percent:
  definition result.partial_period_taxable_base equals $1,400.00
  definition result.applicable_tax_rate equals 25%
  definition result.period_bonuses equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.prior_instalments_of_the_period equals $0.00
  assertion result.instalment_payment_amount = $238.00

#[test]
declaration scope Test_W4IS08_Art40_3_Single_Rounding:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment

scope Test_W4IS08_Art40_3_Single_Rounding:
  definition result.partial_period_taxable_base equals $100.03
  definition result.applicable_tax_rate equals 25%
  definition result.period_bonuses equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.prior_instalments_of_the_period equals $0.00
  assertion result.instalment_payment_amount = $17.01

#[test]
declaration scope Test_W4IS08_Art40_3_Deductions:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment

scope Test_W4IS08_Art40_3_Deductions:
  definition result.partial_period_taxable_base equals $1,400.00
  definition result.applicable_tax_rate equals 25%
  definition result.period_bonuses equals $10.00
  definition result.withholdings_and_payments_on_account equals $20.00
  definition result.prior_instalments_of_the_period equals $30.00
  assertion result.instalment_payment_amount = $178.00

#[test]
declaration scope Test_W4IS08_Art40_3_Negative_Base:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment

scope Test_W4IS08_Art40_3_Negative_Base:
  definition result.partial_period_taxable_base equals -$0.01
  definition result.applicable_tax_rate equals 25%
  definition result.period_bonuses equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.prior_instalments_of_the_period equals $0.00
  assertion result.instalment_payment_amount = $0.00

#[test]
declaration scope Test_W4IS08_Art40_3_Negative_Final_Settlement:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment

scope Test_W4IS08_Art40_3_Negative_Final_Settlement:
  definition result.partial_period_taxable_base equals $0.00
  definition result.applicable_tax_rate equals 25%
  definition result.period_bonuses equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.prior_instalments_of_the_period equals $0.01
  assertion result.instalment_payment_amount = -$0.01

#[test]
declaration scope Test_W4IS08_Art40_3_Five_Sevenths_At_23_Percent:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment

scope Test_W4IS08_Art40_3_Five_Sevenths_At_23_Percent:
  definition result.partial_period_taxable_base equals $1,000.00
  definition result.applicable_tax_rate equals 23%
  definition result.period_bonuses equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.prior_instalments_of_the_period equals $0.00
  assertion result.instalment_payment_amount = $160.00

#[test]
declaration scope Test_W4IS08_Art40_3_Five_Sevenths_At_21_Percent:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment

scope Test_W4IS08_Art40_3_Five_Sevenths_At_21_Percent:
  definition result.partial_period_taxable_base equals $1,000.00
  definition result.applicable_tax_rate equals 21%
  definition result.period_bonuses equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.prior_instalments_of_the_period equals $0.00
  assertion result.instalment_payment_amount = $150.00
```
