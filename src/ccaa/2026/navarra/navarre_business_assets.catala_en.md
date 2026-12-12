> Module Navarre_business_assets

# W2-NA-16 — Elementos afectos e individualización de actividades (arts. 37 y 38)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-16`; artículos: CCAA_NAVARRA 37, CCAA_NAVARRA 38). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `52ee08d3a20aadeb3bbf8152d29b0634cf31a98ce9d080d6083efbaeb6cb96ac`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreAffectedAssets:
  # Art. 37: solo se afecta la parte del bien realmente utilizada y nunca los activos
  # representativos de participación en fondos propios o de cesión de capitales.
  input asset_value content money
  input share_really_used_in_activity content decimal
  input asset_is_equity_or_loan_instrument content boolean
  input asset_used_for_personal_leisure content boolean
  output affected_asset_value content money

declaration scope NavarreBusinessIndividualization:
  # Art. 38: se atribuyen a quien ordena por cuenta propia los medios de producción.
  input business_income_amount content money
  input performs_habitual_personal_direct_management content boolean
  output individual_business_income content money
```
