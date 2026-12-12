> Module Navarre_capital_gains_exemptions

# W2-NA-20 — Incrementos no justificados y exención por reinversión (arts. 44 y 45)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-20`; artículos: CCAA_NAVARRA 44, CCAA_NAVARRA 45). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `4f5c9c0e700a017cd5ffe05b79fdd8cef6916ac0580a651d19a3c0e08c3b5862`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreReinvestmentExemption:
  # Art. 45.1: reinversión en vivienda habitual.
  input transmission_proceeds content money
  input reinvestment_amount content money
  # Art. 45.3: mayores de 65 años, renta vitalicia asegurada, con el tope de 240.000 euros.
  input taxpayer_completed_age content integer
  input annuity_contract_within_six_months content boolean
  input annuity_starts_within_one_year content boolean
  input prior_lifetime_annuity_reinvestments content money
  # Art. 45.2 y 45.4: inmovilizado afecto y entidades emprendedoras, con plazo de un año.
  input reinvestment_in_affected_assets content boolean
  input reinvestment_in_entrepreneurial_entity_within_one_year content boolean
  input capital_gain_amount content money
  internal reinvestment_share content decimal
  internal exempt_amount content decimal
  output exempt_capital_gain content money
  output taxable_capital_gain content money

declaration scope NavarreUnjustifiedIncreases:
  # Art. 44: bienes o derechos cuya tenencia no corresponde a renta o patrimonio declarados.
  input unjustified_asset_market_value content money
  input nonexistent_liability_amount content money
  input ownership_predates_prescription_period content boolean
  output unjustified_increase_in_general_base content money
```
