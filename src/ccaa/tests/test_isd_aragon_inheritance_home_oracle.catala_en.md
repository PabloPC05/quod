> Using Isd_aragon_inheritance_home

# W8-AR-10 · ISD 2026 · Aragón · Sucesiones · vivienda · Oracle

Se contrasta el 100 % con máximo de 200.000 € por adquirente y la excepción por fallecimiento durante el mantenimiento. En colaterales se exige edad superior a 65 años y al menos dos años de convivencia.

## Límite individual y permanencia

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeNegative_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeNegative_Oracle:
  definition result.habitual_home_value equals -$0.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeZero_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeZero_Oracle:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeCent_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeCent_Oracle:
  definition result.habitual_home_value equals $0.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.01
  assertion result.habitual_home_reduction_exact = 0.01
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeBelow_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeBelow_Oracle:
  definition result.habitual_home_value equals $199,999.99
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $199,999.99
  assertion result.habitual_home_reduction_exact = 199999.99
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeLimit_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeLimit_Oracle:
  definition result.habitual_home_value equals $200,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $200,000.00
  assertion result.habitual_home_reduction_exact = 200000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeAbove_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeAbove_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $200,000.00
  assertion result.habitual_home_reduction_exact = 200000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeStateOption_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeStateOption_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeEarlySale_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeEarlySale_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_five_years equals false
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeDeath_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeDeath_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_five_years equals false
  definition result.acquirer_died equals true
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $200,000.00
  assertion result.habitual_home_reduction_exact = 200000.0
```

## Edad y convivencia del colateral

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeAge0_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeAge0_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeAge64_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeAge64_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 64
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeAge65_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeAge65_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeAge66_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeAge66_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $200,000.00
  assertion result.habitual_home_reduction_exact = 200000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeYears0_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeYears0_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 70
  definition result.cohabitation_years equals 0
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeYears1_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeYears1_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 70
  definition result.cohabitation_years equals 1
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeYears2_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeYears2_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 70
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $200,000.00
  assertion result.habitual_home_reduction_exact = 200000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeYears3_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeYears3_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 70
  definition result.cohabitation_years equals 3
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $200,000.00
  assertion result.habitual_home_reduction_exact = 200000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHomeNoLink_Oracle:
  result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHomeNoLink_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
```
