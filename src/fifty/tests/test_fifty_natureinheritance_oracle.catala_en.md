> Using Fifty_natureinheritance

```catala
#[test]
declaration scope OracleFiftyNatureInheritanceCase1:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase1:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $11,728.39

#[test]
declaration scope OracleFiftyNatureInheritanceCase2:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase2:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals false
  assertion result.reduction_amount = $11,728.39

#[test]
declaration scope OracleFiftyNatureInheritanceCase3:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase3:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals false
  definition result.natura_network equals true
  assertion result.reduction_amount = $11,728.39

#[test]
declaration scope OracleFiftyNatureInheritanceCase4:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase4:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals false
  definition result.natura_network equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase5:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase5:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.forest_land equals false
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase6:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase6:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.forest_land equals false
  definition result.protected_natural_area equals true
  definition result.natura_network equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase7:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase7:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.forest_land equals false
  definition result.protected_natural_area equals false
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase8:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase8:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.forest_land equals false
  definition result.protected_natural_area equals false
  definition result.natura_network equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase9:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase9:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase10:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase10:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase11:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase11:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.forest_land equals true
  definition result.protected_natural_area equals false
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase12:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase12:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.forest_land equals true
  definition result.protected_natural_area equals false
  definition result.natura_network equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase13:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase13:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.forest_land equals false
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase14:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase14:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.forest_land equals false
  definition result.protected_natural_area equals true
  definition result.natura_network equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase15:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase15:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.forest_land equals false
  definition result.protected_natural_area equals false
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase16:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase16:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.forest_land equals false
  definition result.protected_natural_area equals false
  definition result.natura_network equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase17:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase17:
  definition result.qualifying_value equals $0.00
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNatureInheritanceCase18:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase18:
  definition result.qualifying_value equals $0.01
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.01

#[test]
declaration scope OracleFiftyNatureInheritanceCase19:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase19:
  definition result.qualifying_value equals $0.09
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.09

#[test]
declaration scope OracleFiftyNatureInheritanceCase20:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase20:
  definition result.qualifying_value equals $0.10
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.10

#[test]
declaration scope OracleFiftyNatureInheritanceCase21:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase21:
  definition result.qualifying_value equals $0.11
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.10

#[test]
declaration scope OracleFiftyNatureInheritanceCase22:
  result scope Fifty_natureinheritance.FiftyNatureInheritance

scope OracleFiftyNatureInheritanceCase22:
  definition result.qualifying_value equals $100.00
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $95.00

```
