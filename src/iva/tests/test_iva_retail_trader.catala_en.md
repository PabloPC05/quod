> Using Iva_retail_trader

# Tests (Coder) — W4-IVR-05

La frontera aplica el «excedido del 80 por 100»: igualdad no basta.

```catala
#[test]
declaration scope Test_W4IVR05_EightyPercent_1:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_W4IVR05_EightyPercent_1:
  # Art. 149.uno.2.º: ventas al público deben exceder el 80 por ciento.
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals true
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.total_sales_of_those_goods equals $1,000.00
  definition result.no_commercial_activity_in_the_prior_year equals false
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  definition result.sales_to_public_entities_or_final_consumers equals $799.99
  assertion result.eighty_percent_requirement_met = false
  assertion result.retail_trader = false
  assertion result.exclusion_causes = [SalesToFinalConsumersBelowEightyPercent]

#[test]
declaration scope Test_W4IVR05_EightyPercent_2:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_W4IVR05_EightyPercent_2:
  # Art. 149.uno.2.º: ventas al público deben exceder el 80 por ciento.
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals true
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.total_sales_of_those_goods equals $1,000.00
  definition result.no_commercial_activity_in_the_prior_year equals false
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  definition result.sales_to_public_entities_or_final_consumers equals $800.00
  assertion result.eighty_percent_requirement_met = false
  assertion result.retail_trader = false
  assertion result.exclusion_causes = [SalesToFinalConsumersBelowEightyPercent]

#[test]
declaration scope Test_W4IVR05_EightyPercent_3:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_W4IVR05_EightyPercent_3:
  # Art. 149.uno.2.º: ventas al público deben exceder el 80 por ciento.
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals true
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.total_sales_of_those_goods equals $1,000.00
  definition result.no_commercial_activity_in_the_prior_year equals false
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  definition result.sales_to_public_entities_or_final_consumers equals $800.01
  assertion result.eighty_percent_requirement_met = true
  assertion result.retail_trader = true
  assertion result.exclusion_causes = []

#[test]
declaration scope Test_W4IVR05_NegativeMoney:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_W4IVR05_NegativeMoney:
  # negative_money: se conserva la comparación al 80 por ciento.
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals true
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.total_sales_of_those_goods equals $1,000.00
  definition result.no_commercial_activity_in_the_prior_year equals false
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  definition result.sales_to_public_entities_or_final_consumers equals -$1.00
  assertion result.eighty_percent_requirement_met = false
  assertion result.retail_trader = false
  assertion result.exclusion_causes = [SalesToFinalConsumersBelowEightyPercent]

#[test]
declaration scope Test_W4IVR05_EmptyAndSingleton:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_W4IVR05_EmptyAndSingleton:
  # empty_and_singleton_list: excepción de falta de actividad previa.
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals true
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.total_sales_of_those_goods equals $1,000.00
  definition result.no_commercial_activity_in_the_prior_year equals true
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  definition result.sales_to_public_entities_or_final_consumers equals $1,000.00
  assertion result.eighty_percent_requirement_met = true
  assertion result.retail_trader = true
  assertion result.exclusion_causes = []
#[test]
declaration scope Test_W4IVR05_NoActivityWithoutIaeCondition:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_W4IVR05_NoActivityWithoutIaeCondition:
  # Art. 149.uno.2.º, párrafo segundo: la falta de actividad previa no basta sin condición IAE.
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals false
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.total_sales_of_those_goods equals $0.00
  definition result.no_commercial_activity_in_the_prior_year equals true
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  definition result.sales_to_public_entities_or_final_consumers equals $0.00
  assertion result.eighty_percent_requirement_met = false
  assertion result.retail_trader = false
  assertion result.exclusion_causes = [SalesToFinalConsumersBelowEightyPercent]
```
