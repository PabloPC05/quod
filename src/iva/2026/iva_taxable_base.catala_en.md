> Module Iva_taxable_base
> Using Fiscal_types

# W4-IVA-01 — Base imponible: importe total de la contraprestación y partidas que se incluyen y se excluyen (art. 78)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-01`; artículos: LIVA 78). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `99bf7254322e8905fb6156991e24e204148ff7e0e315cda8294c6e9ed8fa9ca0`) al implementar el bloque `catala`.

```catala-metadata
declaration scope IvaTaxableBase:
  # Art. 78.uno: la base imponible es el importe total de la contraprestación.
  # Art. 78.dos y 78.tres: partidas que se incluyen y que no se incluyen en ella.
  # Art. 78.cuatro: cuotas repercutidas que no se consignaron expresamente en factura.
  input consideration_amount content money
  input commissions_freight_transport_and_insurance_amount content money
  input price_deferral_interest_amount content money
  input interest_excess_over_usual_market_amount content money
  input subsidies_linked_to_price_amount content money
  input taxes_and_levies_amount content money
  input retained_perceptions_amount content money
  input packaging_and_containers_amount content money
  input debts_assumed_by_recipient_amount content money
  input indemnities_amount content money
  input prior_or_simultaneous_discounts_amount content money
  input sums_paid_in_name_and_on_behalf_of_client_amount content money
  input vat_quota_not_expressly_charged_amount content money
  input express_vat_repercussion_is_mandatory content boolean
  input transaction_is_resolved_with_retained_perceptions content boolean
  internal included_amounts_total content money
  internal excluded_amounts_total content money
  internal vat_quota_included_in_consideration content money
  output taxable_base content money
```
