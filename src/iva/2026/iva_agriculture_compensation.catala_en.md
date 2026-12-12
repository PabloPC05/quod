> Module Iva_agriculture_compensation

# W4-IVR-04 — Régimen especial de la agricultura, ganadería y pesca: compensación a tanto alzado, reintegro y deducción

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-04`; artículos: LIVA 130, LIVA 131, LIVA 134). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ebcdd6509928c9f3f37e645d616069938b66175e6eacf6486e3521be83261dac`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaAgricultureCompensationClass:
  # Art. 130.cinco: clases de operación y porcentaje de la compensación a tanto alzado.
  -- AgriculturalOrForestryProductsAndAccessoryServices
  -- LivestockOrFishingProductsAndAccessoryServices

declaration scope IvaAgricultureCompensation:
  # Art. 130.dos, tres y cinco: compensación a tanto alzado por las cuotas soportadas.
  input operation_class content IvaAgricultureCompensationClass
  input compensation_right_has_arisen content boolean
  input sale_price_of_the_products_or_services content money
  input indirect_taxes_included_in_the_price content money
  input separately_charged_accessory_expenses content money
  input operation_without_monetary_consideration content boolean
  input market_value_of_the_products_or_services content money
  internal compensation_percentage content decimal
  output compensation_amount content money

declaration enumeration IvaAgricultureCompensationRefundObligor:
  # Art. 131: obligado al reintegro de la compensación.
  -- PublicTreasury
  -- AcquirerOrRecipient

declaration scope IvaAgricultureCompensationRefund:
  # Arts. 131 y 134: reintegro de la compensación y su deducción por quien la satisface.
  input operation_is_an_export_or_a_dispatch_to_another_member_state content boolean
  input services_rendered_to_recipients_established_outside_the_application_territory content boolean
  input payer_is_under_the_retail_surcharge_regime content boolean
  input acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime content boolean
  input compensation_paid content money
  output refund_obligor content IvaAgricultureCompensationRefundObligor
  output deductible_compensation content money
  output deduction_excluded content boolean
```
