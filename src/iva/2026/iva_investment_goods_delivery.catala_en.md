> Module Iva_investment_goods_delivery
> Using Fiscal_types

# W4-IVA-12 — Entregas de bienes de inversión durante el período de regularización

## Texto legal literal de la LIVA

###### Artículo 110. Entregas de bienes de inversión durante el período de regularización.

Uno. En los casos de entregas de bienes de inversión durante el período de regularización se efectuará una regularización única por el tiempo de dicho período que quede por transcurrir.

A tal efecto, se aplicarán las siguientes reglas:

1.º Si la entrega estuviere sujeta al impuesto y no exenta, se considerará que el bien de inversión se empleó exclusivamente en la realización de operaciones que originan el derecho a deducir durante todo el año en que se realizó dicha entrega y en los restantes hasta la expiración del período de regularización.

No obstante, no será deducible la diferencia entre la cantidad que resulte de la aplicación de lo dispuesto en el párrafo anterior y el importe de la cuota devengada por la entrega del bien.

2.º Si la entrega resultare exenta o no sujeta, se considerará que el bien de inversión se empleó exclusivamente en la realización de operaciones que no originan el derecho a deducir durante todo el año en que se realizó dicha entrega y en los restantes hasta la expiración del período de regularización.

La regla establecida en el párrafo anterior también será de aplicación en los supuestos en que el sujeto pasivo destinase bienes de inversión a fines que, con arreglo a lo establecido en los artículos 95 y 96 de esta Ley, determinen la aplicación de limitaciones, exclusiones o restricciones del derecho a deducir, durante todo el año en que se produjesen dichas circunstancias y los restantes hasta la terminación del período de regularización.

Se exceptúan de lo previsto en el primer párrafo de esta regla las entregas de bienes de inversión exentas o no sujetas que originen el derecho a la deducción, a las que se aplicará la regla primera. Las deducciones que procedan en este caso no podrán exceder de la cuota que resultaría de aplicar el tipo impositivo vigente en relación con las entregas de bienes de la misma naturaleza al valor interior de los bienes exportados o enviados a otro Estado miembro de la Comunidad.

Dos. La regularización a que se refiere este artículo deberá practicarse incluso en el supuesto de que en los años anteriores no hubiere sido de aplicación la regla de prorrata.

Tres. Lo dispuesto en este artículo será también de aplicación cuando los bienes de inversión se transmitiesen antes de su utilización por el sujeto pasivo.

Cuatro. Lo dispuesto en este artículo no será de aplicación, en ningún caso, a las operaciones a que se refiere el artículo 7, número 1.º, de esta Ley.

## Catala

```catala-metadata
declaration scope IvaInvestmentGoodsDeliveryRegularisation:
  # Art. 110.uno a 110.tres: regularización única por las entregas de bienes de
  # inversión durante el periodo de regularización.
  input delivery_is_taxable_and_not_exempt content boolean
  input delivery_is_exempt_or_not_subject content boolean
  input delivery_originates_right_to_deduction content boolean
  input year_of_delivery content integer
  input regularisation_last_year content integer
  input vat_charged_on_the_delivery_amount content money
  input deduction_for_the_remaining_years_amount content money
  internal limited_deduction_amount content money
  output single_regularisation_applies content boolean
  output remaining_regularisation_years content integer
  output complementary_deduction_amount content money
  output complementary_income_amount content money

declaration scope IvaInvestmentGoodsDeliveryExclusion:
  # Art. 110.cuatro: operaciones del art. 7, número 1.º
  input operation_under_article_7_one content boolean
  output article_110_applies content boolean
```

```catala
scope IvaInvestmentGoodsDeliveryRegularisation:
  definition single_regularisation_applies equals year_of_delivery <= regularisation_last_year and ((delivery_is_taxable_and_not_exempt) or (delivery_is_exempt_or_not_subject))
  definition remaining_regularisation_years equals if single_regularisation_applies then regularisation_last_year - year_of_delivery + 1 else 0
  definition limited_deduction_amount equals Money.min of (Money.max of $0, deduction_for_the_remaining_years_amount), (Money.max of $0, vat_charged_on_the_delivery_amount)
  definition complementary_deduction_amount equals if single_regularisation_applies and delivery_is_taxable_and_not_exempt then Money.max of $0, limited_deduction_amount else if single_regularisation_applies and delivery_is_exempt_or_not_subject and delivery_originates_right_to_deduction then Money.min of (Money.max of $0, deduction_for_the_remaining_years_amount), (Money.max of $0, vat_charged_on_the_delivery_amount) else $0
  definition complementary_income_amount equals if single_regularisation_applies and (delivery_is_exempt_or_not_subject and not delivery_originates_right_to_deduction) then Money.max of $0, deduction_for_the_remaining_years_amount else $0

scope IvaInvestmentGoodsDeliveryExclusion:
  definition article_110_applies equals not operation_under_article_7_one
```
