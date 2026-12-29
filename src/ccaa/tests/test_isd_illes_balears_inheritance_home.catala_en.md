> Using Isd_illes_balears_inheritance_home

# W8-IB-05 · Pruebas del Coder · vivienda y seguro

Edad cumplida al devengo conforme a los ADR 002 y 003. El mantenimiento
y la muerte dentro del quinquenio comparten una entrada booleana.

```catala
#[test]
declaration scope Test_W8IB05_Coder_ZeroBelow:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_ZeroBelow:
  definition result.habitual_home_value equals -$0.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals -$0.01
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_ZeroAt:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_ZeroAt:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_ZeroAbove:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_ZeroAbove:
  definition result.habitual_home_value equals $0.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.01
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $0.01
  assertion result.habitual_home_reduction_exact = 0.01
  assertion result.life_insurance_reduction = $0.01
  assertion result.life_insurance_reduction_exact = 0.01
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_HomeBelow:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_HomeBelow:
  definition result.habitual_home_value equals $270,151.19
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $270,151.19
  assertion result.habitual_home_reduction_exact = 270151.19
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_HomeAt:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_HomeAt:
  definition result.habitual_home_value equals $270,151.20
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $270,151.20
  assertion result.habitual_home_reduction_exact = 270151.20
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_HomeAbove:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_HomeAbove:
  definition result.habitual_home_value equals $270,151.21
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $270,151.20
  assertion result.habitual_home_reduction_exact = 270151.20
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_InsuranceBelow:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_InsuranceBelow:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $11,999.99
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $100,000.00
  assertion result.habitual_home_reduction_exact = 100000.0
  assertion result.life_insurance_reduction = $11,999.99
  assertion result.life_insurance_reduction_exact = 11999.99
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_InsuranceAt:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_InsuranceAt:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $12,000.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $100,000.00
  assertion result.habitual_home_reduction_exact = 100000.0
  assertion result.life_insurance_reduction = $12,000.00
  assertion result.life_insurance_reduction_exact = 12000.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_InsuranceAbove:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_InsuranceAbove:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $12,000.01
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $100,000.00
  assertion result.habitual_home_reduction_exact = 100000.0
  assertion result.life_insurance_reduction = $12,000.00
  assertion result.life_insurance_reduction_exact = 12000.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_Age0:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_Age0:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_Age64:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_Age64:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 64
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_Age65:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_Age65:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $100,000.00
  assertion result.habitual_home_reduction_exact = 100000.0
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_Age66:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_Age66:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $100,000.00
  assertion result.habitual_home_reduction_exact = 100000.0
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_Years0:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_Years0:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_Years1:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_Years1:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 1
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_Years2:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_Years2:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $100,000.00
  assertion result.habitual_home_reduction_exact = 100000.0
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_Years3:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_Years3:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 3
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $100,000.00
  assertion result.habitual_home_reduction_exact = 100000.0
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_NoKinship:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_NoKinship:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_Breach:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_Breach:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals false
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $15,000.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
  assertion result.life_insurance_reduction = $12,000.00
  assertion result.life_insurance_reduction_exact = 12000.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_Consolidation:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_Consolidation:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals true
  definition result.previous_usufruct_relief equals $42,000.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $42,000.00
  assertion result.habitual_home_reduction_exact = 42000.0
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_SeparateContracts:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_SeparateContracts:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $24,000.00
  definition result.exceptional_life_insurance equals $60,000.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $100,000.00
  assertion result.habitual_home_reduction_exact = 100000.0
  assertion result.life_insurance_reduction = $72,000.00
  assertion result.life_insurance_reduction_exact = 72000.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_Transitional:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_Transitional:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $24,000.00
  definition result.exceptional_life_insurance equals $60,000.00
  definition result.transitional_insurance_relief_applies equals true
  assertion result.habitual_home_reduction = $100,000.00
  assertion result.habitual_home_reduction_exact = 100000.0
  assertion result.life_insurance_reduction = $60,000.00
  assertion result.life_insurance_reduction_exact = 60000.0
```

```catala
#[test]
declaration scope Test_W8IB05_Coder_ExceptionalOnly:
  output result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Coder_ExceptionalOnly:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $60,000.00
  definition result.transitional_insurance_relief_applies equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
  assertion result.life_insurance_reduction = $60,000.00
  assertion result.life_insurance_reduction_exact = 60000.0
```
