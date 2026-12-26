> Using Iva_agriculture_scope

# Tests (Coder) — W4-IVR-03

Casos calculados directamente de los arts. 124, 126 y 127 LIVA y arts. 43 a 46 RIVA.

```catala
#[test]
declaration scope Test_W4IVR03_Volume_1:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_W4IVR03_Volume_1:
  # RIVA 43.2: 250.000 euros; se excluye solo si se supera.
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $249,999.99
  definition result.prior_year_other_operations_volume equals $0
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true

#[test]
declaration scope Test_W4IVR03_Volume_2:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_W4IVR03_Volume_2:
  # RIVA 43.2: 250.000 euros; se excluye solo si se supera.
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $250,000.00
  definition result.prior_year_other_operations_volume equals $0
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true

#[test]
declaration scope Test_W4IVR03_Volume_3:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_W4IVR03_Volume_3:
  # RIVA 43.2: 250.000 euros; se excluye solo si se supera.
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $250,000.01
  definition result.prior_year_other_operations_volume equals $0
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals $0
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = [OperationsVolumeExceeded]
  assertion result.excluded = true
  assertion result.applicable = false

#[test]
declaration scope Test_W4IVR03_Adquisiciones_1:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_W4IVR03_Adquisiciones_1:
  # Art. 124.dos.6.º: se excluye al superar 150.000 euros.
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0
  definition result.prior_year_other_operations_volume equals $0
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

#[test]
declaration scope Test_W4IVR03_Adquisiciones_2:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_W4IVR03_Adquisiciones_2:
  # Art. 124.dos.6.º: se excluye al superar 150.000 euros.
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0
  definition result.prior_year_other_operations_volume equals $0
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

#[test]
declaration scope Test_W4IVR03_Adquisiciones_3:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_W4IVR03_Adquisiciones_3:
  # Art. 124.dos.6.º: se excluye al superar 150.000 euros.
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals $0
  definition result.prior_year_other_operations_volume equals $0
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

#[test]
declaration scope Test_W4IVR03_Servicios_1:
  output result scope Iva_agriculture_scope.IvaAgricultureObjectiveScope

scope Test_W4IVR03_Servicios_1:
  # Art. 127.dos: u = 200 euros sobre volumen principal de 1.000 euros.
  definition result.obtains_natural_products_directly_from_crops_exploitations_or_catches equals true
  definition result.products_used_for_transformation_elaboration_or_manufacture equals false
  definition result.products_marketed_mixed_with_goods_acquired_from_third_parties equals false
  definition result.products_marketed_continuously_in_fixed_establishments_outside_the_exploitation equals false
  definition result.products_marketed_in_establishments_where_other_activities_are_performed equals false
  definition result.activity_class equals Absent
  definition result.services_are_accessory_to_the_exploitation equals true
  definition result.services_rendered_with_the_ordinary_means_of_the_exploitation equals true
  definition result.services_contribute_to_the_recipient_production equals true
  definition result.prior_year_accessory_services_amount equals $199.99
  definition result.prior_year_main_operations_volume equals $1,000.00
  assertion result.accessory_services_included = true

#[test]
declaration scope Test_W4IVR03_Servicios_2:
  output result scope Iva_agriculture_scope.IvaAgricultureObjectiveScope

scope Test_W4IVR03_Servicios_2:
  # Art. 127.dos: u = 200 euros sobre volumen principal de 1.000 euros.
  definition result.obtains_natural_products_directly_from_crops_exploitations_or_catches equals true
  definition result.products_used_for_transformation_elaboration_or_manufacture equals false
  definition result.products_marketed_mixed_with_goods_acquired_from_third_parties equals false
  definition result.products_marketed_continuously_in_fixed_establishments_outside_the_exploitation equals false
  definition result.products_marketed_in_establishments_where_other_activities_are_performed equals false
  definition result.activity_class equals Absent
  definition result.services_are_accessory_to_the_exploitation equals true
  definition result.services_rendered_with_the_ordinary_means_of_the_exploitation equals true
  definition result.services_contribute_to_the_recipient_production equals true
  definition result.prior_year_accessory_services_amount equals $200.00
  definition result.prior_year_main_operations_volume equals $1,000.00
  assertion result.accessory_services_included = true

#[test]
declaration scope Test_W4IVR03_Servicios_3:
  output result scope Iva_agriculture_scope.IvaAgricultureObjectiveScope

scope Test_W4IVR03_Servicios_3:
  # Art. 127.dos: u = 200 euros sobre volumen principal de 1.000 euros.
  definition result.obtains_natural_products_directly_from_crops_exploitations_or_catches equals true
  definition result.products_used_for_transformation_elaboration_or_manufacture equals false
  definition result.products_marketed_mixed_with_goods_acquired_from_third_parties equals false
  definition result.products_marketed_continuously_in_fixed_establishments_outside_the_exploitation equals false
  definition result.products_marketed_in_establishments_where_other_activities_are_performed equals false
  definition result.activity_class equals Absent
  definition result.services_are_accessory_to_the_exploitation equals true
  definition result.services_rendered_with_the_ordinary_means_of_the_exploitation equals true
  definition result.services_contribute_to_the_recipient_production equals true
  definition result.prior_year_accessory_services_amount equals $200.01
  definition result.prior_year_main_operations_volume equals $1,000.00
  assertion result.accessory_services_included = false

#[test]
declaration scope Test_W4IVR03_NegativeMoney:
  output result scope Iva_agriculture_scope.IvaAgricultureApplicability

scope Test_W4IVR03_NegativeMoney:
  # negative_money: los importes negativos no superan los límites.
  definition result.holds_an_agricultural_forestry_livestock_or_fishing_exploitation equals true
  definition result.leases_out_or_assigns_the_exploitation equals false
  definition result.integrated_livestock_farming equals false
  definition result.is_merchant_company equals false
  definition result.is_cooperative_or_agrarian_transformation_company equals false
  definition result.prior_year_operations_volume equals -$1.00
  definition result.prior_year_other_operations_volume equals $0
  definition result.regulation_operations_volume_limit equals $250,000.00
  definition result.prior_year_acquisitions_and_imports equals -$1.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.renounced_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.renounced_the_agriculture_regime equals false
  definition result.previously_excluded_for_exceeding_volume_limits equals false
  definition result.volume_limits_exceeded_in_successive_years equals false
  assertion result.exclusion_causes = []
  assertion result.excluded = false
  assertion result.applicable = true

#[test]
declaration scope Test_W4IVR03_EmptyAndSingleton:
  output result scope Iva_agriculture_scope.IvaAgricultureObjectiveScope

scope Test_W4IVR03_EmptyAndSingleton:
  # empty_and_singleton_list: exclusion list vacía y activity_class Absent.
  definition result.obtains_natural_products_directly_from_crops_exploitations_or_catches equals true
  definition result.products_used_for_transformation_elaboration_or_manufacture equals false
  definition result.products_marketed_mixed_with_goods_acquired_from_third_parties equals false
  definition result.products_marketed_continuously_in_fixed_establishments_outside_the_exploitation equals false
  definition result.products_marketed_in_establishments_where_other_activities_are_performed equals false
  definition result.activity_class equals Absent
  definition result.services_are_accessory_to_the_exploitation equals false
  definition result.services_rendered_with_the_ordinary_means_of_the_exploitation equals false
  definition result.services_contribute_to_the_recipient_production equals false
  definition result.prior_year_accessory_services_amount equals $0
  definition result.prior_year_main_operations_volume equals $0
  assertion result.products_excluded_from_the_regime = false
  assertion result.activity_included_in_the_regime = true
  assertion result.accessory_services_included = false
```
