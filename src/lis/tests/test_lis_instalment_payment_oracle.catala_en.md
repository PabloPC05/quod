> Using Lis_instalment_payment

# Tests (Oracle) — W4-IS-08 Pagos fraccionados (LIS art. 40)

Valores calculados manualmente desde la spec congelada de `docs/wave4_backlog/sociedades.json`
y el texto fijado de LIS art. 40 (`sources/lis_27_2014/2026/BOE-A-2014-12328.md:2208-2236`).
Se prueban los cuatro puntos requeridos para cada umbral y la clase `negative_money`.

## Art. 40.1 y 40.3: obligación y umbral de 6 millones

```catala
#[test]
declaration scope Oracle_W4IS08_Turnover_0:
  output result scope Lis_instalment_payment.LisInstalmentPaymentObligation
scope Oracle_W4IS08_Turnover_0:
  definition result.entity_under_article_29_4_or_5 equals false
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.period_instalment_option_exercised equals false
  assertion result.instalment_payment_required = true
  assertion result.period_instalment_modality_compulsory = false
  assertion result.period_instalment_modality_applies = false

#[test]
declaration scope Oracle_W4IS08_Turnover_5_999_999_99:
  output result scope Lis_instalment_payment.LisInstalmentPaymentObligation
scope Oracle_W4IS08_Turnover_5_999_999_99:
  definition result.entity_under_article_29_4_or_5 equals false
  definition result.net_turnover_previous_twelve_months equals $5,999,999.99
  definition result.period_instalment_option_exercised equals false
  assertion result.period_instalment_modality_compulsory = false
  assertion result.period_instalment_modality_applies = false

#[test]
declaration scope Oracle_W4IS08_Turnover_6_000_000_00:
  output result scope Lis_instalment_payment.LisInstalmentPaymentObligation
scope Oracle_W4IS08_Turnover_6_000_000_00:
  definition result.entity_under_article_29_4_or_5 equals false
  definition result.net_turnover_previous_twelve_months equals $6,000,000.00
  definition result.period_instalment_option_exercised equals false
  assertion result.period_instalment_modality_compulsory = false
  assertion result.period_instalment_modality_applies = false

#[test]
declaration scope Oracle_W4IS08_Turnover_6_000_000_01:
  output result scope Lis_instalment_payment.LisInstalmentPaymentObligation
scope Oracle_W4IS08_Turnover_6_000_000_01:
  definition result.entity_under_article_29_4_or_5 equals false
  definition result.net_turnover_previous_twelve_months equals $6,000,000.01
  definition result.period_instalment_option_exercised equals false
  assertion result.period_instalment_modality_compulsory = true
  assertion result.period_instalment_modality_applies = true
```

El art. 40.3 dice «haya superado» 6 millones: el valor exacto no supera el umbral; un céntimo
por encima sí. El art. 40.2 y 40.3 dan cuatro puntos del importe cero: base `0`, `-0.01`,
`0.00`, `0.01`. La base negativa es una entrada de frontera de la clase obligatoria y su
resultado aritmético es `-0.00`, es decir, cero.

```catala
#[test]
declaration scope Oracle_W4IS08_Prior_Base_Zero:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment
scope Oracle_W4IS08_Prior_Base_Zero:
  definition result.prior_period_gross_tax equals $0.00
  definition result.prior_period_deductions_and_bonuses equals $0.00
  definition result.prior_period_withholdings_and_payments_on_account equals $0.00
  assertion result.instalment_payment_amount = $0.00

#[test]
declaration scope Oracle_W4IS08_Prior_Base_Negative_Cent:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment
scope Oracle_W4IS08_Prior_Base_Negative_Cent:
  definition result.prior_period_gross_tax equals -$0.01
  definition result.prior_period_deductions_and_bonuses equals $0.00
  definition result.prior_period_withholdings_and_payments_on_account equals $0.00
  assertion result.instalment_payment_amount = $0.00

#[test]
declaration scope Oracle_W4IS08_Prior_Base_At_Zero:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment
scope Oracle_W4IS08_Prior_Base_At_Zero:
  definition result.prior_period_gross_tax equals $0.00
  definition result.prior_period_deductions_and_bonuses equals $0.00
  definition result.prior_period_withholdings_and_payments_on_account equals $0.00
  assertion result.instalment_payment_amount = $0.00

#[test]
declaration scope Oracle_W4IS08_Prior_Base_One_Cent:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment
scope Oracle_W4IS08_Prior_Base_One_Cent:
  definition result.prior_period_gross_tax equals $0.01
  definition result.prior_period_deductions_and_bonuses equals $0.00
  definition result.prior_period_withholdings_and_payments_on_account equals $0.00
  assertion result.instalment_payment_amount = $0.00
```

## Art. 40.2: 18 %

Los cuatro puntos del porcentaje son cuota base `0`, `99.99`, `100.00`, `100.01`. Con 18 %,
los importes respectivos son `0.00`, `18.00`, `18.00`, `18.00` tras redondeo monetario único.

```catala
#[test]
declaration scope Oracle_W4IS08_18_Base_Zero:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment
scope Oracle_W4IS08_18_Base_Zero:
  definition result.prior_period_gross_tax equals $0.00
  definition result.prior_period_deductions_and_bonuses equals $0.00
  definition result.prior_period_withholdings_and_payments_on_account equals $0.00
  assertion result.instalment_payment_amount = $0.00

#[test]
declaration scope Oracle_W4IS08_18_Base_99_99:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment
scope Oracle_W4IS08_18_Base_99_99:
  definition result.prior_period_gross_tax equals $99.99
  definition result.prior_period_deductions_and_bonuses equals $0.00
  definition result.prior_period_withholdings_and_payments_on_account equals $0.00
  assertion result.instalment_payment_amount = $18.00

#[test]
declaration scope Oracle_W4IS08_18_Base_100:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment
scope Oracle_W4IS08_18_Base_100:
  definition result.prior_period_gross_tax equals $100.00
  definition result.prior_period_deductions_and_bonuses equals $0.00
  definition result.prior_period_withholdings_and_payments_on_account equals $0.00
  assertion result.instalment_payment_amount = $18.00

#[test]
declaration scope Oracle_W4IS08_18_Base_100_01:
  output result scope Lis_instalment_payment.LisPriorPeriodInstalmentPayment
scope Oracle_W4IS08_18_Base_100_01:
  definition result.prior_period_gross_tax equals $100.01
  definition result.prior_period_deductions_and_bonuses equals $0.00
  definition result.prior_period_withholdings_and_payments_on_account equals $0.00
  assertion result.instalment_payment_amount = $18.00
```

## Art. 40.3: cinco séptimos del tipo

La clave 17 del modelo 202 (ADR 011, adenda al §8.1) da 17 puntos enteros para el
25 % (125/7) y 16 para el 23 % (115/7). El 17 % de 999,99, 1.000 y 1.000,01 euros
da 170,00 euros en los tres casos tras el redondeo monetario.

```catala
#[test]
declaration scope Oracle_W4IS08_Period_Base_Zero:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment
scope Oracle_W4IS08_Period_Base_Zero:
  definition result.partial_period_taxable_base equals $0.00
  definition result.applicable_tax_rate equals 25%
  definition result.period_bonuses equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.prior_instalments_of_the_period equals $0.00
  assertion result.instalment_payment_amount = $0.00

#[test]
declaration scope Oracle_W4IS08_Period_Base_999_99:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment
scope Oracle_W4IS08_Period_Base_999_99:
  definition result.partial_period_taxable_base equals $999.99
  definition result.applicable_tax_rate equals 25%
  definition result.period_bonuses equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.prior_instalments_of_the_period equals $0.00
  assertion result.instalment_payment_amount = $170.00

#[test]
declaration scope Oracle_W4IS08_Period_Base_1000:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment
scope Oracle_W4IS08_Period_Base_1000:
  definition result.partial_period_taxable_base equals $1,000.00
  definition result.applicable_tax_rate equals 25%
  definition result.period_bonuses equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.prior_instalments_of_the_period equals $0.00
  assertion result.instalment_payment_amount = $170.00

#[test]
declaration scope Oracle_W4IS08_Period_Base_1000_01:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment
scope Oracle_W4IS08_Period_Base_1000_01:
  definition result.partial_period_taxable_base equals $1,000.01
  definition result.applicable_tax_rate equals 25%
  definition result.period_bonuses equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.prior_instalments_of_the_period equals $0.00
  assertion result.instalment_payment_amount = $170.00

#[test]
declaration scope Oracle_W4IS08_Period_ERD:
  output result scope Lis_instalment_payment.LisPeriodInstalmentPayment
scope Oracle_W4IS08_Period_ERD:
  definition result.partial_period_taxable_base equals $70,000.00
  definition result.applicable_tax_rate equals 23%
  definition result.period_bonuses equals $200.00
  definition result.withholdings_and_payments_on_account equals $300.00
  definition result.prior_instalments_of_the_period equals $2,000.00
  assertion result.instalment_payment_amount = $8,700.00
```
