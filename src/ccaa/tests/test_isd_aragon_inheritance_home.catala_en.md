> Using Isd_aragon_inheritance_home

# W8-AR-10 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdInheritanceHome_Value0Zero:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Value0Zero:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Value0Below:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Value0Below:
  definition result.habitual_home_value equals -$0.01
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Value0At:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Value0At:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Value0Above:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Value0Above:
  definition result.habitual_home_value equals $0.01
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.01
  assertion result.habitual_home_reduction_exact = 0.01

#[test]
declaration scope Test_AragonIsdInheritanceHome_Value200000Zero:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Value200000Zero:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Value200000Below:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Value200000Below:
  definition result.habitual_home_value equals $199,999.99
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $199,999.99
  assertion result.habitual_home_reduction_exact = 199999.99

#[test]
declaration scope Test_AragonIsdInheritanceHome_Value200000At:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Value200000At:
  definition result.habitual_home_value equals $200,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $200,000.00
  assertion result.habitual_home_reduction_exact = 200000.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Value200000Above:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Value200000Above:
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

#[test]
declaration scope Test_AragonIsdInheritanceHome_Age0:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Age0:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Age64:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Age64:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 64
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Age65:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Age65:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Age66:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Age66:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $100.00
  assertion result.habitual_home_reduction_exact = 100.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Cohabitation0:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Cohabitation0:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 0
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Cohabitation1:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Cohabitation1:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 1
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Cohabitation2:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Cohabitation2:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $100.00
  assertion result.habitual_home_reduction_exact = 100.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Cohabitation3:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Cohabitation3:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 3
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $100.00
  assertion result.habitual_home_reduction_exact = 100.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Retention0:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Retention0:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals false
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Retention4:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Retention4:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals false
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Retention5:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Retention5:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $100.00
  assertion result.habitual_home_reduction_exact = 100.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Retention6:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Retention6:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $100.00
  assertion result.habitual_home_reduction_exact = 100.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Death:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Death:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals false
  definition result.acquirer_died equals true
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $100.00
  assertion result.habitual_home_reduction_exact = 100.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_Direct:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_Direct:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 20
  definition result.cohabitation_years equals 0
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals true
  assertion result.habitual_home_reduction = $100.00
  assertion result.habitual_home_reduction_exact = 100.0

#[test]
declaration scope Test_AragonIsdInheritanceHome_StateOption:
  output result scope Isd_aragon_inheritance_home.AragonIsdInheritanceHome

scope Test_AragonIsdInheritanceHome_StateOption:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_five_years equals true
  definition result.acquirer_died equals false
  definition result.housing_option equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
```
