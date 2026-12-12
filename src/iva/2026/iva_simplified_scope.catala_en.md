> Module Iva_simplified_scope

# W4-IVR-01 — Régimen simplificado: ámbito subjetivo, causas de exclusión y renuncia

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-01`; artículos: LIVA 122). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e73fb73d858dc6660a1682df6b1bf5fec0353e648cb8b968d1721f56249ab59a`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaSimplifiedExclusionCause:
  # Art. 122.dos y RIVA 36.1: causas de exclusión del régimen simplificado.
  -- OtherActivitiesOutsideTheSimplifiedRegime
  -- GeneralActivitiesIncomeVolumeExceeded
  -- AgriculturalActivitiesIncomeVolumeExceeded
  -- AcquisitionsAndImportsVolumeExceeded
  -- ObjectiveEstimateRegimeRenouncedOrExcluded
  -- ActivityLimitsFixedByTheMinisterExceeded
  -- SimplifiedRegimeObjectiveScopeAmended

declaration scope IvaSimplifiedApplicability:
  # Art. 122.uno, dos y tres; RIVA 34, 35 y 36: quién tributa por el régimen simplificado.
  input is_individual_or_income_attribution_entity content boolean
  input all_members_are_individuals content boolean
  input carries_out_activities_listed_by_the_ministerial_order content boolean
  input activity_limits_fixed_by_the_minister_exceeded content boolean
  input prior_year_income_from_general_activities content money
  input prior_year_income_from_agricultural_activities content money
  input prior_year_acquisitions_and_imports_excluding_fixed_assets content money
  input other_activities_outside_the_simplified_regime content boolean
  input other_activities_under_agriculture_or_retail_surcharge content boolean
  input renounced_or_excluded_from_the_objective_estimate_regime content boolean
  input renounced_the_simplified_regime content boolean
  input objective_scope_amended_by_regulation content boolean
  internal general_activities_income_limit content money
  internal agricultural_activities_income_limit content money
  internal acquisitions_and_imports_limit content money
  internal renunciation_minimum_years content integer
  output exclusion_causes content list of IvaSimplifiedExclusionCause
  output applicable content boolean
```
