> Using Isd_illes_balears_inheritance_farm

# W8-IB-10 · Pruebas del Coder · explotación agraria

```catala
#[test]
declaration scope Test_W8IB10_Coder_ZeroBelow:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_ZeroBelow:
  definition result.farm_value equals -$0.01
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_ZeroAt:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_ZeroAt:
  definition result.farm_value equals $0.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_ZeroAbove:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_ZeroAbove:
  definition result.farm_value equals $0.01
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $0.01
  assertion result.farm_reduction_exact = 0.01
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_AreaBelow:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_AreaBelow:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 129.99
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $100,000.00
  assertion result.farm_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_AreaAt:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_AreaAt:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $100,000.00
  assertion result.farm_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_AreaAbove:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_AreaAbove:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 130.01
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $60,000.00
  assertion result.farm_reduction_exact = 60000.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_NoHome:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_NoHome:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $100,000.00
  assertion result.farm_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_EntirelyExcluded:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_EntirelyExcluded:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $100,000.00
  definition result.accessory_area equals 140.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_IncomeZero:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_IncomeZero:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.0
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_IncomeBelow:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_IncomeBelow:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.4999
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_IncomeAt:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_IncomeAt:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_IncomeAbove:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_IncomeAbove:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $100,000.00
  assertion result.farm_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_Missing_qualified_relationship:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_Missing_qualified_relationship:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals false
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_Missing_balearic_farm:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_Missing_balearic_farm:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals false
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_Missing_affected_assets:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_Missing_affected_assets:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals false
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_Missing_retained_or_death:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_Missing_retained_or_death:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals false
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_Missing_registry_notified:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_Missing_registry_notified:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals false
  definition result.income_met_before_fourth_year_end equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB10_Coder_Missing_income_met_before_fourth_year_end:
  output result scope Isd_illes_balears_inheritance_farm.BalearicIslandsIsdInheritanceFarm

scope Test_W8IB10_Coder_Missing_income_met_before_fourth_year_end:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $40,000.00
  definition result.accessory_area equals 130.0
  definition result.registry_notified equals true
  definition result.income_met_before_fourth_year_end equals false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```
