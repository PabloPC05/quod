> Module Lis_tax_rate
> Using Fiscal_types
> Using Fiscal_math

# W4-IS-06 — Tipo de gravamen: tipo general, escala de micropymes y tipos reducidos, con las especialidades de 2026

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-06`; artículos: LIS 29). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `55a07a7da1cb8336ac5e6734f3342374b84d9f9d138a35728866d3f01f096061`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LisTaxRate:
  # Art. 29.1: tipo general, escala de las entidades con cifra de negocios inferior a 1 millón,
  # tipo de las entidades del art. 101 y tipo de las entidades de nueva creación. La DT 44.ª.2
  # fija las especialidades de los períodos impositivos que se inicien dentro de 2026.
  input net_turnover_previous_period content money
  input entity_meets_article_101 content boolean
  input entity_is_newly_created content boolean
  input positive_base_period_ordinal_as_new_entity content integer
  input entity_is_asset_holding_entity content boolean
  input tax_period_days content integer
  internal microenterprise_scale_first_limit content money
  internal microenterprise_scale_applies content boolean
  internal reduced_dimension_rate_applies content boolean
  internal new_creation_rate_applies content boolean
  output single_tax_rate content decimal
  output single_tax_rate_applies content boolean
  output applicable_scale content list of Fiscal_math.ScaleBracket
  output scale_applies content boolean
```
