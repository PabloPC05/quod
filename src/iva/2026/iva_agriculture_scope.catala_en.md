> Module Iva_agriculture_scope

# W4-IVR-03 — Régimen especial de la agricultura, ganadería y pesca: ámbito subjetivo, actividades excluidas y servicios accesorios

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-03`; artículos: LIVA 124, LIVA 126, LIVA 127). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `0b8b7ce2db64b74714a9da0c378b6b49a3c3dadcd617fcea150661cdbe67145f`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaAgricultureExclusionCause:
  # Art. 124.uno y dos; RIVA 43.2: causas de exclusión del régimen especial agrario.
  -- HoldingLeasedOutOrAssigned
  -- IntegratedLivestockFarming
  -- MerchantCompany
  -- CooperativeOrAgrarianTransformationCompany
  -- OperationsVolumeExceeded
  -- OtherOperationsVolumeExceeded
  -- AcquisitionsAndImportsVolumeExceeded
  -- ObjectiveEstimateRegimeRenounced
  -- SimplifiedRegimeRenounced

declaration scope IvaAgricultureApplicability:
  # Art. 124; RIVA 43: titulares de explotaciones y exclusiones del régimen especial.
  input holds_an_agricultural_forestry_livestock_or_fishing_exploitation content boolean
  input leases_out_or_assigns_the_exploitation content boolean
  input integrated_livestock_farming content boolean
  input is_merchant_company content boolean
  input is_cooperative_or_agrarian_transformation_company content boolean
  input prior_year_operations_volume content money
  input prior_year_other_operations_volume content money
  input regulation_operations_volume_limit content money
  input prior_year_acquisitions_and_imports content money
  input activity_started_in_the_prior_year content boolean
  input renounced_the_objective_estimate_regime content boolean
  input renounced_the_simplified_regime content boolean
  input renounced_the_agriculture_regime content boolean
  input previously_excluded_for_exceeding_volume_limits content boolean
  input volume_limits_exceeded_in_successive_years content boolean
  internal acquisitions_and_imports_limit content money
  output exclusion_causes content list of IvaAgricultureExclusionCause
  output excluded content boolean
  output applicable content boolean
  output reentry_after_limits_not_exceeded content boolean

declaration enumeration IvaAgricultureNonEligibleActivity:
  # Art. 126.dos: actividades a las que no se aplica el régimen especial.
  -- RecreationalHuntingExploitation
  -- MaritimeFishing
  -- IndependentLivestockFarming
  -- ServicesOtherThanAccessoryServices

declaration scope IvaAgricultureObjectiveScope:
  # Arts. 125, 126 y 127; RIVA 45 y 46: explotaciones, productos y servicios accesorios.
  # `Absent` en `activity_class` es «ninguna de las cuatro actividades del art. 126.dos», de
  # modo que el ámbito del art. 125 se decide solo por el hecho de obtener productos
  # naturales; una clase presente excluye siempre (ADR 027 §1).
  input obtains_natural_products_directly_from_crops_exploitations_or_catches content boolean
  input products_used_for_transformation_elaboration_or_manufacture content boolean
  input products_marketed_mixed_with_goods_acquired_from_third_parties content boolean
  input products_marketed_continuously_in_fixed_establishments_outside_the_exploitation content boolean
  input products_marketed_in_establishments_where_other_activities_are_performed content boolean
  input activity_class content optional of IvaAgricultureNonEligibleActivity
  input services_are_accessory_to_the_exploitation content boolean
  input services_rendered_with_the_ordinary_means_of_the_exploitation content boolean
  input services_contribute_to_the_recipient_production content boolean
  input prior_year_accessory_services_amount content money
  input prior_year_main_operations_volume content money
  output products_excluded_from_the_regime content boolean
  output activity_included_in_the_regime content boolean
  output accessory_services_included content boolean
```
