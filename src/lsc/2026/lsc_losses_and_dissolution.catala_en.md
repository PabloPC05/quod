> Module Lsc_losses_and_dissolution
> Using Fiscal_types

# W4-LSC-08 — Reducción obligatoria y disolución por pérdidas

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/lsc.json`, ticket `W4-LSC-08`; artículos: LSC 327, LSC 363). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a3d72e31e0a6e8f7529545ed6ffebb7a07b22232b1f039abd98aa7ca1edfd1be`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LscMandatoryCapitalReduction:
  # Art. 327: en la sociedad anónima la reducción del capital es obligatoria cuando las pérdidas
  # han disminuido el patrimonio neto por debajo de las dos terceras partes de la cifra del
  # capital y ha transcurrido un ejercicio social sin haberse recuperado el patrimonio neto.
  input is_public_limited_company content boolean
  input share_capital content money
  input net_assets content money
  input financial_year_elapsed_without_recovery content boolean
  internal net_assets_below_two_thirds content boolean
  output mandatory_reduction_threshold content money
  output mandatory_capital_reduction_due content boolean

declaration scope LscDissolutionByLosses:
  # Art. 363.1.e): disolución por pérdidas que dejen reducido el patrimonio neto a una cantidad
  # inferior a la mitad del capital social, a no ser que este se aumente o se reduzca en la
  # medida suficiente, y siempre que no sea procedente solicitar la declaración de concurso.
  input share_capital content money
  input net_assets content money
  input capital_modified_to_sufficient_amount content boolean
  input insolvency_proceedings_applicable content boolean
  internal net_assets_below_half content boolean
  output dissolution_threshold content money
  output dissolution_by_losses_due content boolean

declaration scope LscDissolutionByCapitalBelowLegalMinimum:
  # Art. 363.1.f): disolución por reducción del capital social por debajo del mínimo legal que no
  # sea consecuencia del cumplimiento de una ley.
  input share_capital content money
  input minimum_share_capital content money
  input consequence_of_legal_compliance content boolean
  internal capital_below_legal_minimum content boolean
  output dissolution_by_capital_below_minimum_due content boolean
```
