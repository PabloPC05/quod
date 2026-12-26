> Using Iva_retail_trader

# Tests (Oracle) — W4-IVR-05 Comerciante minorista (arts. 148 y 149 LIVA; arts. 54 y 59 RIVA)

Oracle ciego: resultados deducidos del texto oficial fijado en `sources/liva_37_1992/2026/`, con la interfaz congelada; no se consultó implementación ni tests del Coder.

## Frontera del 80 %

El art. 149.uno.2.º exige que las contraprestaciones a la Seguridad Social y consumidores finales «hubiese excedido del 80 por 100». Por tanto, igualdad exacta no alcanza el requisito; solo un porcentaje mayor lo cumple. Los importes se expresan sobre ventas totales de 100,00 €.

`negative_money` prueba importe negativo. `empty_and_singleton_list` se cubre con la excepción del art. 149.uno.2.º.a), que deja la lista vacía, y con una única causa por actividad fuera del sector reglamentario.

```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Trader_sales_80pct_1:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_Oracle_Iva_Retail_Trader_sales_80pct_1:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals true
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.sales_to_public_entities_or_final_consumers equals $0.00
  definition result.total_sales_of_those_goods equals $100.00
  definition result.no_commercial_activity_in_the_prior_year equals false
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  assertion result.eighty_percent_requirement_met = false
  assertion result.retail_trader = false
  assertion result.exclusion_causes = [SalesToFinalConsumersBelowEightyPercent]

#[test]
declaration scope Test_Oracle_Iva_Retail_Trader_sales_80pct_2:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_Oracle_Iva_Retail_Trader_sales_80pct_2:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals true
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.sales_to_public_entities_or_final_consumers equals $79.99
  definition result.total_sales_of_those_goods equals $100.00
  definition result.no_commercial_activity_in_the_prior_year equals false
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  assertion result.eighty_percent_requirement_met = false
  assertion result.retail_trader = false
  assertion result.exclusion_causes = [SalesToFinalConsumersBelowEightyPercent]

#[test]
declaration scope Test_Oracle_Iva_Retail_Trader_sales_80pct_3:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_Oracle_Iva_Retail_Trader_sales_80pct_3:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals true
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.sales_to_public_entities_or_final_consumers equals $80.00
  definition result.total_sales_of_those_goods equals $100.00
  definition result.no_commercial_activity_in_the_prior_year equals false
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  assertion result.eighty_percent_requirement_met = false
  assertion result.retail_trader = false
  assertion result.exclusion_causes = [SalesToFinalConsumersBelowEightyPercent]

#[test]
declaration scope Test_Oracle_Iva_Retail_Trader_sales_80pct_4:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_Oracle_Iva_Retail_Trader_sales_80pct_4:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals true
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.sales_to_public_entities_or_final_consumers equals $80.01
  definition result.total_sales_of_those_goods equals $100.00
  definition result.no_commercial_activity_in_the_prior_year equals false
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  assertion result.eighty_percent_requirement_met = true
  assertion result.retail_trader = true
  assertion result.exclusion_causes = []

#[test]
declaration scope Test_Oracle_Iva_Retail_Trader_negative_money:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_Oracle_Iva_Retail_Trader_negative_money:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals true
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.sales_to_public_entities_or_final_consumers equals -$0.01
  definition result.total_sales_of_those_goods equals $100.00
  definition result.no_commercial_activity_in_the_prior_year equals false
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  assertion result.eighty_percent_requirement_met = false
  assertion result.retail_trader = false
  assertion result.exclusion_causes = [SalesToFinalConsumersBelowEightyPercent]

#[test]
declaration scope Test_Oracle_Iva_Retail_Trader_singleton_exclusion_list:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_Oracle_Iva_Retail_Trader_singleton_exclusion_list:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals true
  definition result.activity_is_in_a_sector_determined_by_regulation equals false
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.sales_to_public_entities_or_final_consumers equals $80.01
  definition result.total_sales_of_those_goods equals $100.00
  definition result.no_commercial_activity_in_the_prior_year equals false
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  assertion result.eighty_percent_requirement_met = true
  assertion result.retail_trader = false
  assertion result.exclusion_causes = [ActivityNotListedByTheMinisterialOrder]

#[test]
declaration scope Test_Oracle_Iva_Retail_Trader_empty_exclusion_list_by_iaa_exception:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_Oracle_Iva_Retail_Trader_empty_exclusion_list_by_iaa_exception:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals true
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.sales_to_public_entities_or_final_consumers equals $0.00
  definition result.total_sales_of_those_goods equals $100.00
  definition result.no_commercial_activity_in_the_prior_year equals true
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  assertion result.eighty_percent_requirement_met = true
  assertion result.retail_trader = true
  assertion result.exclusion_causes = []
#[test]
declaration scope Test_Oracle_Iva_Retail_Trader_no_activity_without_iae_condition:
  output result scope Iva_retail_trader.IvaRetailTraderCondition

scope Test_Oracle_Iva_Retail_Trader_no_activity_without_iae_condition:
  # El art. 149.uno.2.º condiciona la excepción por falta de actividad a la condición IAE.
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.retail_trader_under_iae_rules equals false
  definition result.activity_is_in_a_sector_determined_by_regulation equals true
  definition result.habitually_delivers_movable_or_livestock_goods equals true
  definition result.goods_have_been_manufactured_elaborated_or_transformed equals false
  definition result.sales_to_public_entities_or_final_consumers equals $0.00
  definition result.total_sales_of_those_goods equals $0.00
  definition result.no_commercial_activity_in_the_prior_year equals true
  definition result.applies_objective_estimate_with_signs_indices_and_modules equals false
  assertion result.eighty_percent_requirement_met = false
  assertion result.retail_trader = false
  assertion result.exclusion_causes = [SalesToFinalConsumersBelowEightyPercent]
```
