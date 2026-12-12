> Module Iva_base_special_rules
> Using Fiscal_types

# W4-IVA-02 — Base imponible: reglas especiales de la contraprestación no dineraria, el precio único, el autoconsumo, la vinculación, las comisiones, el oro y la divisa (art. 79)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-02`; artículos: LIVA 79). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `5acc2fd6c07897c7ba93d731399806f5a8b5de32d21ac67a615b5c626490516b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope IvaNonMonetaryConsideration:
  # Art. 79.uno: contraprestación no dineraria o parcialmente dineraria.
  input agreed_amount_in_money content money
  input value_by_self_consumption_rules content money
  input monetary_part_amount content money
  input agreed_amount_is_accredited content boolean
  internal partial_monetary_total content money
  output taxable_base content money

declaration scope IvaMixedOperationSplit:
  # Art. 79.dos: varios bienes o servicios con precio único, en proporción al
  # valor de mercado de cada uno.
  # `split_applies` dice si el reparto del párrafo primero rige para la
  # operación, es decir, si el párrafo segundo no lo excluye por accesoriedad: es
  # un predicado legal y no informa de si el cociente es calculable (ADR 022 §1).
  # Con la suma de valores de mercado en $0.00 el reparto rige igualmente y las
  # dos bases son $0.00; con un precio único positivo ese dato es error del
  # llamador (ADR 003 §4.4). Si la accesoriedad excluye el reparto, las dos bases
  # son también $0.00 y el precio se grava con la operación principal.
  input single_price_amount content money
  input goods_market_value content money
  input services_market_value content money
  input is_accessory_prestation_of_a_principal_operation content boolean
  internal market_value_total content money
  internal goods_share content decimal
  internal services_share content decimal
  output split_applies content boolean
  output goods_taxable_base content money
  output services_taxable_base content money

declaration enumeration IvaSelfConsumptionClass:
  # Art. 79.tres, reglas 1.ª a 3.ª, y art. 79.cuatro.
  -- GoodsDeliveredInTheSameStateAsAcquired
  -- GoodsTransformedByTheTaxpayer
  -- GoodsWhoseValueHasAltered
  -- Services

declaration scope IvaSelfConsumptionBase:
  # Art. 79.tres y 79.cuatro: base imponible del autoconsumo y de la
  # transferencia de bienes.
  input self_consumption_class content IvaSelfConsumptionClass
  input acquisition_base_amount content money
  input cost_of_goods_and_services_used content money
  input personnel_expenses_amount content money
  input value_at_delivery content money
  input service_provision_cost content money
  input assigned_assets_depreciation_amount content money
  internal transformation_cost content money
  output taxable_base content money

declaration scope IvaLinkedPartyBase:
  # Art. 79.cinco: valor normal de mercado cuando existe vinculación.
  input parties_are_linked content boolean
  input stipulated_consideration content money
  input normal_market_value content money
  input recipient_has_total_deduction_right content boolean
  input taxpayer_applies_prorrata content boolean
  input operation_generates_right_to_deduction content boolean
  internal stipulated_below_market_value content boolean
  internal stipulated_above_market_value content boolean
  internal valuation_rule_condition_met content boolean
  output market_value_rule_applies content boolean
  output taxable_base content money

declaration enumeration IvaCommissionOperationClass:
  # Art. 79.seis a 79.nueve: operaciones de comisión en nombre propio.
  -- GoodsFromPrincipalToCommissionAgent
  -- GoodsFromCommissionAgentToPrincipal
  -- ServiceRenderedForThirdParty
  -- ServiceAcquiredForThirdParty

declaration scope IvaCommissionBase:
  # Art. 79.seis a 79.nueve: base imponible de las operaciones del comitente y
  # del comisionista que actúa en nombre propio.
  input commission_operation_class content IvaCommissionOperationClass
  input consideration_agreed_by_commission_agent content money
  input commission_amount content money
  output taxable_base content money

declaration scope IvaInvestmentGoldSuppliedBase:
  # Art. 79.diez: oro de inversión aportado por el destinatario cuya adquisición
  # o importación estuvo exenta.
  input consideration_amount content money
  input investment_gold_market_value_at_accrual content money
  input operation_uses_investment_gold_supplied_by_recipient content boolean
  input recipient_gold_acquisition_was_exempt content boolean
  output taxable_base content money

declaration scope IvaForeignCurrencyBase:
  # Art. 79.once: contraprestación fijada en moneda distinta de la española.
  input consideration_in_foreign_currency content money
  input bank_of_spain_selling_rate_at_accrual content decimal
  output taxable_base content money
```
