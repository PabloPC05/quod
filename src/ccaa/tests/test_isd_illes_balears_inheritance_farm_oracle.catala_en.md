> Using Isd_illes_balears_inheritance_farm

# W8-IB-10 · ISD 2026 · Illes Balears · Sucesiones · explotación agraria

ADR 084 · CCAA_ILLES_BALEARS 32

Se exige renta agraria superior al 50 % antes de finalizar el cuarto año. Al exceder de 130 m²
se excluye el valor de la vivienda accesoria del total de la explotación.

El parentesco hasta tercer grado, la comunicación, la afectación y la permanencia a cinco años
llegan como hechos. La liquidación complementaria del mes siguiente no es salida de este
contrato.

```catala
#[test]
declaration scope Test_W8IB10_Negative_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Negative_Oracle:
  definition result.farm_value equals -$0.01
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB10_Zero_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Zero_Oracle:
  definition result.farm_value equals $0.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB10_Cent_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Cent_Oracle:
  definition result.farm_value equals $0.01
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.01)
  assertion (result.farm_reduction_exact = 0.01)

#[test]
declaration scope Test_W8IB10_IncomeZero_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_IncomeZero_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.0
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB10_IncomeFortyNine_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_IncomeFortyNine_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.49
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB10_IncomeBelow_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_IncomeBelow_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.4999
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB10_IncomeAtHalf_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_IncomeAtHalf_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB10_IncomeAboveHalf_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_IncomeAboveHalf_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $120,000.00)
  assertion (result.farm_reduction_exact = 120000.0)

#[test]
declaration scope Test_W8IB10_IncomeFiftyOne_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_IncomeFiftyOne_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.51
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $120,000.00)
  assertion (result.farm_reduction_exact = 120000.0)

#[test]
declaration scope Test_W8IB10_AreaBelow_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_AreaBelow_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $35,000.00
  definition result.accessory_area equals 129.99
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $120,000.00)
  assertion (result.farm_reduction_exact = 120000.0)

#[test]
declaration scope Test_W8IB10_AreaAt_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_AreaAt_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $35,000.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $120,000.00)
  assertion (result.farm_reduction_exact = 120000.0)

#[test]
declaration scope Test_W8IB10_AreaAbove_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_AreaAbove_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $35,000.00
  definition result.accessory_area equals 130.01
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $85,000.00)
  assertion (result.farm_reduction_exact = 85000.0)

#[test]
declaration scope Test_W8IB10_OnlyExcludedHome_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_OnlyExcludedHome_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $120,000.00
  definition result.accessory_area equals 140.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB10_FourthDegree_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_FourthDegree_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals false
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB10_OtherTerritory_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_OtherTerritory_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals false
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB10_Unaffected_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Unaffected_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals false
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB10_RetentionBreach_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_RetentionBreach_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals false
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB10_LateIncome_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_LateIncome_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals false
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB10_MissingNotice_Oracle:
  result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_MissingNotice_Oracle:
  definition result.farm_value equals $120,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals false
  definition result.income_met_before_fourth_year_end equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
```
