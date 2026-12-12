> Module Iva_investment_goods_delivery
> Using Fiscal_types

# W4-IVA-12 — Entregas de bienes de inversión durante el período de regularización

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-12`; artículos: LIVA 110). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ea5c09b7980c5879e3c17535627ffd8c4eb26f305f4e429753bed38533a9dd86`) al implementar el bloque `catala`.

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
