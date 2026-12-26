> Using Iva_agriculture_scope

# Tests (Oracle) — W4-IVR-03 Régimen especial de la agricultura, ganadería y pesca: ámbito subjetivo, exclusiones y servicios accesorios

Oracle ciego: valores calculados desde la spec congelada y el texto literal fijado en `sources/liva_37_1992/2026/`, sin consultar código ni tests del Coder.

## Fronteras y clases de entrada

- Arts. 124 y RIVA 43: 250.000,00 € para el volumen de actividades agrarias y para el resto de operaciones, y 150.000,00 € para adquisiciones: la exclusión solo se activa al superar el importe.
- Art. 127.dos: los servicios accesorios dejan de incluirse cuando exceden el 20 % del volumen de operaciones principales. Con 100,00 €, el disparo estricto ocurre sobre 20,00 €.
- `negative_money`: importe negativo en una entrada de dinero. `empty_and_singleton_list`: lista de causas vacía y lista de una causa; `Absent` y clase singleton en la actividad opcional.

```catala
#[test]
declaration scope Test_Oracle_Iva_Agriculture_regulated_limit_1:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_regulated_limit_1:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0.00
  definition result.prior_year_other_operations_volume equals $0.00
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_regulated_limit_2:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_regulated_limit_2:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $249,999.99
  definition result.prior_year_other_operations_volume equals $0.00
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_regulated_limit_3:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_regulated_limit_3:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $250,000.00
  definition result.prior_year_other_operations_volume equals $0.00
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_regulated_limit_4:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_regulated_limit_4:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $250,000.01
  definition result.prior_year_other_operations_volume equals $0.00
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = [OperationsVolumeExceeded]
  assertion result.excluded = true
  assertion result.applicable = false
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_other_limit_1:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_other_limit_1:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0.00
  definition result.prior_year_other_operations_volume equals $0.00
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_other_limit_2:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_other_limit_2:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0.00
  definition result.prior_year_other_operations_volume equals $249,999.99
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_other_limit_3:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_other_limit_3:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0.00
  definition result.prior_year_other_operations_volume equals $250,000.00
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_other_limit_4:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_other_limit_4:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0.00
  definition result.prior_year_other_operations_volume equals $250,000.01
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = [OtherOperationsVolumeExceeded]
  assertion result.excluded = true
  assertion result.applicable = false
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_acquisitions_limit_1:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_acquisitions_limit_1:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0.00
  definition result.prior_year_other_operations_volume equals $0.00
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_acquisitions_limit_2:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_acquisitions_limit_2:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0.00
  definition result.prior_year_other_operations_volume equals $0.00
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $149,999.99
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_acquisitions_limit_3:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_acquisitions_limit_3:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0.00
  definition result.prior_year_other_operations_volume equals $0.00
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $150,000.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_acquisitions_limit_4:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_acquisitions_limit_4:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0.00
  definition result.prior_year_other_operations_volume equals $0.00
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $150,000.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = [AcquisitionsAndImportsVolumeExceeded]
  assertion result.excluded = true
  assertion result.applicable = false
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_negative_money:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_negative_money:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals -$0.01
  definition result.prior_year_other_operations_volume equals $0.00
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_singleton_exclusion_list:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_Oracle_Iva_Agriculture_singleton_exclusion_list:
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals true
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0.00
  definition result.prior_year_other_operations_volume equals $0.00
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = [MerchantCompany]
  assertion result.excluded = true
  assertion result.applicable = false
  assertion result.reentry_after_limits_not_exceeded = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_accessory_services_20pct_1:
  output result scope Iva_agriculture_scope.IvaAgricultureObjectiveScope

scope Test_Oracle_Iva_Agriculture_accessory_services_20pct_1:
  definition result.obtains_natural_products_directly_from_crops_exploitations_or_catches equals true
  definition result.products_used_for_transformation_elaboration_or_manufacture equals false
  definition result.products_marketed_mixed_with_goods_acquired_from_third_parties equals false
  definition result.products_marketed_continuously_in_fixed_establishments_outside_the_exploitation equals false
  definition result.products_marketed_in_establishments_where_other_activities_are_performed equals false
  definition result.activity_class equals Absent
  definition result.services_are_accessory_to_the_exploitation equals true
  definition result.services_rendered_with_the_ordinary_means_of_the_exploitation equals true
  definition result.services_contribute_to_the_recipient_production equals true
  definition result.prior_year_accessory_services_amount equals $0.00
  definition result.prior_year_main_operations_volume equals $100.00
  assertion result.products_excluded_from_the_regime = false
  assertion result.activity_included_in_the_regime = true
  assertion result.accessory_services_included = true

#[test]
declaration scope Test_Oracle_Iva_Agriculture_accessory_services_20pct_2:
  output result scope Iva_agriculture_scope.IvaAgricultureObjectiveScope

scope Test_Oracle_Iva_Agriculture_accessory_services_20pct_2:
  definition result.obtains_natural_products_directly_from_crops_exploitations_or_catches equals true
  definition result.products_used_for_transformation_elaboration_or_manufacture equals false
  definition result.products_marketed_mixed_with_goods_acquired_from_third_parties equals false
  definition result.products_marketed_continuously_in_fixed_establishments_outside_the_exploitation equals false
  definition result.products_marketed_in_establishments_where_other_activities_are_performed equals false
  definition result.activity_class equals Absent
  definition result.services_are_accessory_to_the_exploitation equals true
  definition result.services_rendered_with_the_ordinary_means_of_the_exploitation equals true
  definition result.services_contribute_to_the_recipient_production equals true
  definition result.prior_year_accessory_services_amount equals $19.99
  definition result.prior_year_main_operations_volume equals $100.00
  assertion result.products_excluded_from_the_regime = false
  assertion result.activity_included_in_the_regime = true
  assertion result.accessory_services_included = true

#[test]
declaration scope Test_Oracle_Iva_Agriculture_accessory_services_20pct_3:
  output result scope Iva_agriculture_scope.IvaAgricultureObjectiveScope

scope Test_Oracle_Iva_Agriculture_accessory_services_20pct_3:
  definition result.obtains_natural_products_directly_from_crops_exploitations_or_catches equals true
  definition result.products_used_for_transformation_elaboration_or_manufacture equals false
  definition result.products_marketed_mixed_with_goods_acquired_from_third_parties equals false
  definition result.products_marketed_continuously_in_fixed_establishments_outside_the_exploitation equals false
  definition result.products_marketed_in_establishments_where_other_activities_are_performed equals false
  definition result.activity_class equals Absent
  definition result.services_are_accessory_to_the_exploitation equals true
  definition result.services_rendered_with_the_ordinary_means_of_the_exploitation equals true
  definition result.services_contribute_to_the_recipient_production equals true
  definition result.prior_year_accessory_services_amount equals $20.00
  definition result.prior_year_main_operations_volume equals $100.00
  assertion result.products_excluded_from_the_regime = false
  assertion result.activity_included_in_the_regime = true
  assertion result.accessory_services_included = true

#[test]
declaration scope Test_Oracle_Iva_Agriculture_accessory_services_20pct_4:
  output result scope Iva_agriculture_scope.IvaAgricultureObjectiveScope

scope Test_Oracle_Iva_Agriculture_accessory_services_20pct_4:
  definition result.obtains_natural_products_directly_from_crops_exploitations_or_catches equals true
  definition result.products_used_for_transformation_elaboration_or_manufacture equals false
  definition result.products_marketed_mixed_with_goods_acquired_from_third_parties equals false
  definition result.products_marketed_continuously_in_fixed_establishments_outside_the_exploitation equals false
  definition result.products_marketed_in_establishments_where_other_activities_are_performed equals false
  definition result.activity_class equals Absent
  definition result.services_are_accessory_to_the_exploitation equals true
  definition result.services_rendered_with_the_ordinary_means_of_the_exploitation equals true
  definition result.services_contribute_to_the_recipient_production equals true
  definition result.prior_year_accessory_services_amount equals $20.01
  definition result.prior_year_main_operations_volume equals $100.00
  assertion result.products_excluded_from_the_regime = false
  assertion result.activity_included_in_the_regime = true
  assertion result.accessory_services_included = false

#[test]
declaration scope Test_Oracle_Iva_Agriculture_objective_negative_money:
  output result scope Iva_agriculture_scope.IvaAgricultureObjectiveScope

scope Test_Oracle_Iva_Agriculture_objective_negative_money:
  definition result.obtains_natural_products_directly_from_crops_exploitations_or_catches equals true
  definition result.products_used_for_transformation_elaboration_or_manufacture equals false
  definition result.products_marketed_mixed_with_goods_acquired_from_third_parties equals false
  definition result.products_marketed_continuously_in_fixed_establishments_outside_the_exploitation equals false
  definition result.products_marketed_in_establishments_where_other_activities_are_performed equals false
  definition result.activity_class equals Absent
  definition result.services_are_accessory_to_the_exploitation equals true
  definition result.services_rendered_with_the_ordinary_means_of_the_exploitation equals true
  definition result.services_contribute_to_the_recipient_production equals true
  definition result.prior_year_accessory_services_amount equals -$0.01
  definition result.prior_year_main_operations_volume equals $100.00
  assertion result.products_excluded_from_the_regime = false
  assertion result.activity_included_in_the_regime = true
  assertion result.accessory_services_included = true

#[test]
declaration scope Test_Oracle_Iva_Agriculture_singleton_noneligible_activity:
  output result scope Iva_agriculture_scope.IvaAgricultureObjectiveScope

scope Test_Oracle_Iva_Agriculture_singleton_noneligible_activity:
  definition result.obtains_natural_products_directly_from_crops_exploitations_or_catches equals true
  definition result.products_used_for_transformation_elaboration_or_manufacture equals false
  definition result.products_marketed_mixed_with_goods_acquired_from_third_parties equals false
  definition result.products_marketed_continuously_in_fixed_establishments_outside_the_exploitation equals false
  definition result.products_marketed_in_establishments_where_other_activities_are_performed equals false
  definition result.activity_class equals Present content RecreationalHuntingExploitation
  definition result.services_are_accessory_to_the_exploitation equals true
  definition result.services_rendered_with_the_ordinary_means_of_the_exploitation equals true
  definition result.services_contribute_to_the_recipient_production equals true
  definition result.prior_year_accessory_services_amount equals $0.00
  definition result.prior_year_main_operations_volume equals $100.00
  assertion result.products_excluded_from_the_regime = false
  assertion result.activity_included_in_the_regime = false
  assertion result.accessory_services_included = true
```
