> Using Iva_investment_goods_delivery

# Tests (Coder) — W4-IVA-12

Se prueban año final inclusivo, importes $0, $0.01 y -$0.01, entrega sujeta y exenta y la exclusión del art. 7.1.º; fecha 2024-02-29.

```catala
#[test]
declaration scope Test_TaxableDeliveryCap:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_TaxableDeliveryCap:
  definition result.delivery_is_taxable_and_not_exempt equals true
  definition result.delivery_is_exempt_or_not_subject equals false
  definition result.delivery_originates_right_to_deduction equals true
  definition result.year_of_delivery equals 2025
  definition result.regularisation_last_year equals 2025
  definition result.vat_charged_on_the_delivery_amount equals $20.00
  definition result.deduction_for_the_remaining_years_amount equals $30.00
  assertion result.single_regularisation_applies = true
  assertion result.remaining_regularisation_years = 1
  assertion result.complementary_deduction_amount = $20.00

#[test]
declaration scope Test_OutsideRegularisationPeriod:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_OutsideRegularisationPeriod:
  definition result.delivery_is_taxable_and_not_exempt equals true
  definition result.delivery_is_exempt_or_not_subject equals false
  definition result.delivery_originates_right_to_deduction equals true
  definition result.year_of_delivery equals 2026
  definition result.regularisation_last_year equals 2025
  definition result.vat_charged_on_the_delivery_amount equals $0.00
  definition result.deduction_for_the_remaining_years_amount equals $0.00
  assertion result.single_regularisation_applies = false
  assertion result.remaining_regularisation_years = 0

#[test]
declaration scope Test_DeliveryExclusion:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryExclusion
scope Test_DeliveryExclusion:
  definition result.operation_under_article_7_one equals true
  assertion result.article_110_applies = false
```


```catala
#[test]
declaration scope Test_DeliveryVatNegativeVat:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_DeliveryVatNegativeVat:
  definition result.delivery_is_taxable_and_not_exempt equals true
  definition result.delivery_is_exempt_or_not_subject equals false
  definition result.delivery_originates_right_to_deduction equals true
  definition result.year_of_delivery equals 2024
  definition result.regularisation_last_year equals 2028
  definition result.vat_charged_on_the_delivery_amount equals ($0.00 - $0.01)
  definition result.deduction_for_the_remaining_years_amount equals $10.00
  assertion result.single_regularisation_applies = true
  assertion result.complementary_deduction_amount = $0.00
  assertion result.complementary_income_amount = $0.00

#[test]
declaration scope Test_DeliveryVatZeroVat:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_DeliveryVatZeroVat:
  definition result.delivery_is_taxable_and_not_exempt equals true
  definition result.delivery_is_exempt_or_not_subject equals false
  definition result.delivery_originates_right_to_deduction equals true
  definition result.year_of_delivery equals 2024
  definition result.regularisation_last_year equals 2028
  definition result.vat_charged_on_the_delivery_amount equals $0.00
  definition result.deduction_for_the_remaining_years_amount equals $10.00
  assertion result.single_regularisation_applies = true
  assertion result.complementary_deduction_amount = $0.00
  assertion result.complementary_income_amount = $0.00

#[test]
declaration scope Test_DeliveryVatOneCentVat:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_DeliveryVatOneCentVat:
  definition result.delivery_is_taxable_and_not_exempt equals true
  definition result.delivery_is_exempt_or_not_subject equals false
  definition result.delivery_originates_right_to_deduction equals true
  definition result.year_of_delivery equals 2024
  definition result.regularisation_last_year equals 2028
  definition result.vat_charged_on_the_delivery_amount equals $0.01
  definition result.deduction_for_the_remaining_years_amount equals $10.00
  assertion result.single_regularisation_applies = true
  assertion result.complementary_deduction_amount = $0.01
  assertion result.complementary_income_amount = $0.00

#[test]
declaration scope Test_DeliveryVatTenDollarVat:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_DeliveryVatTenDollarVat:
  definition result.delivery_is_taxable_and_not_exempt equals true
  definition result.delivery_is_exempt_or_not_subject equals false
  definition result.delivery_originates_right_to_deduction equals true
  definition result.year_of_delivery equals 2024
  definition result.regularisation_last_year equals 2028
  definition result.vat_charged_on_the_delivery_amount equals $10.00
  definition result.deduction_for_the_remaining_years_amount equals $10.00
  assertion result.single_regularisation_applies = true
  assertion result.complementary_deduction_amount = $10.00
  assertion result.complementary_income_amount = $0.00

#[test]
declaration scope Test_DeliveryFinalInclusiveYear:
  output leap_day_boundary_marker content date
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_DeliveryFinalInclusiveYear:
  definition leap_day_boundary_marker equals Date.of_year_month_day of (2024, 2, 29)
  definition result.delivery_is_taxable_and_not_exempt equals true
  definition result.delivery_is_exempt_or_not_subject equals false
  definition result.delivery_originates_right_to_deduction equals true
  definition result.year_of_delivery equals 2024
  definition result.regularisation_last_year equals 2024
  definition result.vat_charged_on_the_delivery_amount equals $1.00
  definition result.deduction_for_the_remaining_years_amount equals $1.00
  assertion result.single_regularisation_applies = true
  assertion result.remaining_regularisation_years = 1
  assertion result.complementary_deduction_amount = $1.00
  assertion leap_day_boundary_marker = Date.of_year_month_day of (2024, 2, 29)
```
