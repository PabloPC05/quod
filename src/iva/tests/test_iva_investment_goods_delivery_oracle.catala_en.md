> Using Iva_investment_goods_delivery

# Tests (Oracle) — W4-IVA-12

## Artículo 110: regularización única en el año de entrega y hasta el final del período

```catala
#[test]
declaration scope Test_W4IVA12_Taxable_Delivery_Capped_By_Charged_VAT_Oracle:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_W4IVA12_Taxable_Delivery_Capped_By_Charged_VAT_Oracle:
  definition result.delivery_is_taxable_and_not_exempt equals true
  definition result.delivery_is_exempt_or_not_subject equals false
  definition result.delivery_originates_right_to_deduction equals true
  definition result.year_of_delivery equals 2024
  definition result.regularisation_last_year equals 2028
  definition result.vat_charged_on_the_delivery_amount equals $80.00
  definition result.deduction_for_the_remaining_years_amount equals $100.00
  assertion result.single_regularisation_applies = true
  assertion result.remaining_regularisation_years = 5
  assertion result.complementary_deduction_amount = $80.00
  assertion result.complementary_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA12_Zero_VAT_Cap_At_Threshold_Oracle:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_W4IVA12_Zero_VAT_Cap_At_Threshold_Oracle:
  definition result.delivery_is_taxable_and_not_exempt equals true
  definition result.delivery_is_exempt_or_not_subject equals false
  definition result.delivery_originates_right_to_deduction equals true
  definition result.year_of_delivery equals 2028
  definition result.regularisation_last_year equals 2028
  definition result.vat_charged_on_the_delivery_amount equals $0.00
  definition result.deduction_for_the_remaining_years_amount equals $25.00
  assertion result.single_regularisation_applies = true
  assertion result.remaining_regularisation_years = 1
  assertion result.complementary_deduction_amount = $0.00
  assertion result.complementary_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA12_Exempt_Delivery_Creates_Complementary_Income_Oracle:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_W4IVA12_Exempt_Delivery_Creates_Complementary_Income_Oracle:
  definition result.delivery_is_taxable_and_not_exempt equals false
  definition result.delivery_is_exempt_or_not_subject equals true
  definition result.delivery_originates_right_to_deduction equals false
  definition result.year_of_delivery equals 2025
  definition result.regularisation_last_year equals 2028
  definition result.vat_charged_on_the_delivery_amount equals $0.00
  definition result.deduction_for_the_remaining_years_amount equals $30.00
  assertion result.single_regularisation_applies = true
  assertion result.remaining_regularisation_years = 4
  assertion result.complementary_deduction_amount = $0.00
  assertion result.complementary_income_amount = $30.00
```

```catala
#[test]
declaration scope Test_W4IVA12_Exempt_Delivery_With_Deduction_Right_Uses_First_Rule_Oracle:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_W4IVA12_Exempt_Delivery_With_Deduction_Right_Uses_First_Rule_Oracle:
  definition result.delivery_is_taxable_and_not_exempt equals false
  definition result.delivery_is_exempt_or_not_subject equals true
  definition result.delivery_originates_right_to_deduction equals true
  definition result.year_of_delivery equals 2027
  definition result.regularisation_last_year equals 2028
  definition result.vat_charged_on_the_delivery_amount equals $12.00
  definition result.deduction_for_the_remaining_years_amount equals $20.00
  assertion result.single_regularisation_applies = true
  assertion result.remaining_regularisation_years = 2
  assertion result.complementary_deduction_amount = $12.00
  assertion result.complementary_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA12_Outside_Regularisation_Period_Oracle:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_W4IVA12_Outside_Regularisation_Period_Oracle:
  definition result.delivery_is_taxable_and_not_exempt equals true
  definition result.delivery_is_exempt_or_not_subject equals false
  definition result.delivery_originates_right_to_deduction equals true
  definition result.year_of_delivery equals 2029
  definition result.regularisation_last_year equals 2028
  definition result.vat_charged_on_the_delivery_amount equals $10.00
  definition result.deduction_for_the_remaining_years_amount equals $10.00
  assertion result.single_regularisation_applies = false
  assertion result.remaining_regularisation_years = 0
  assertion result.complementary_deduction_amount = $0.00
  assertion result.complementary_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA12_Article_7_One_Exclusion_Oracle:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryExclusion
scope Test_W4IVA12_Article_7_One_Exclusion_Oracle:
  definition result.operation_under_article_7_one equals true
  assertion result.article_110_applies = false
```

```catala
#[test]
declaration scope Test_W4IVA12_Ordinary_Operation_Article_110_Applies_Oracle:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryExclusion
scope Test_W4IVA12_Ordinary_Operation_Article_110_Applies_Oracle:
  definition result.operation_under_article_7_one equals false
  assertion result.article_110_applies = true
```


```catala
#[test]
declaration scope Test_DeliveryVatNegativeVat_Oracle:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_DeliveryVatNegativeVat_Oracle:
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
declaration scope Test_DeliveryVatZeroVat_Oracle:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_DeliveryVatZeroVat_Oracle:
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
declaration scope Test_DeliveryVatOneCentVat_Oracle:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_DeliveryVatOneCentVat_Oracle:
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
declaration scope Test_DeliveryVatTenDollarVat_Oracle:
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_DeliveryVatTenDollarVat_Oracle:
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
declaration scope Test_DeliveryFinalInclusiveYear_Oracle:
  output leap_day_boundary_marker content date
  output result scope Iva_investment_goods_delivery.IvaInvestmentGoodsDeliveryRegularisation
scope Test_DeliveryFinalInclusiveYear_Oracle:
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
