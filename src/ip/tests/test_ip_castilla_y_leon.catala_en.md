> Using Ip_castilla_y_leon
> Using Ip_liquidable_base
> Using Fiscal_types
> Using Fiscal_math

# Tests (Coder) — W7-IPC-08 — Ip_castilla_y_leon

```catala

#[test]
declaration scope Test_Ip_castilla_y_leon_StatutoryMinimum:
  output result scope Ip_castilla_y_leon.IpCastillaYLeonParameters
  output applied_minimum scope Ip_liquidable_base.IpExemptMinimum

scope Test_Ip_castilla_y_leon_StatutoryMinimum:
  definition applied_minimum.regional_minimum_approved equals result.regional_minimum_approved
  definition applied_minimum.regional_minimum_amount equals result.regional_minimum_amount
  definition applied_minimum.taxes_under_real_obligation equals false
  assertion result.regional_minimum_approved = false
  assertion result.regional_minimum_amount = $0.00
  assertion applied_minimum.statutory_minimum_applied = true
  assertion applied_minimum.exempt_minimum = $700,000.00

#[test]
declaration scope Test_Ip_castilla_y_leon_Boundary_0:
  output result scope Ip_castilla_y_leon.IpCastillaYLeonProtectedAssets

scope Test_Ip_castilla_y_leon_Boundary_0:
  definition result.protected_assets_value equals $0.00
  assertion result.regional_exempt_assets_value = $0.00

#[test]
declaration scope Test_Ip_castilla_y_leon_Boundary_1:
  output result scope Ip_castilla_y_leon.IpCastillaYLeonProtectedAssets

scope Test_Ip_castilla_y_leon_Boundary_1:
  definition result.protected_assets_value equals $0.01
  assertion result.regional_exempt_assets_value = $0.01

#[test]
declaration scope Test_Ip_castilla_y_leon_Boundary_2:
  output result scope Ip_castilla_y_leon.IpCastillaYLeonProtectedAssets

scope Test_Ip_castilla_y_leon_Boundary_2:
  definition result.protected_assets_value equals $699,999.99
  assertion result.regional_exempt_assets_value = $699,999.99

#[test]
declaration scope Test_Ip_castilla_y_leon_Boundary_3:
  output result scope Ip_castilla_y_leon.IpCastillaYLeonProtectedAssets

scope Test_Ip_castilla_y_leon_Boundary_3:
  definition result.protected_assets_value equals $700,000.00
  assertion result.regional_exempt_assets_value = $700,000.00

#[test]
declaration scope Test_Ip_castilla_y_leon_Boundary_4:
  output result scope Ip_castilla_y_leon.IpCastillaYLeonProtectedAssets

scope Test_Ip_castilla_y_leon_Boundary_4:
  definition result.protected_assets_value equals $700,000.01
  assertion result.regional_exempt_assets_value = $700,000.01

#[test]
declaration scope Test_Ip_castilla_y_leon_NegativeMoney:
  output result scope Ip_castilla_y_leon.IpCastillaYLeonProtectedAssets

scope Test_Ip_castilla_y_leon_NegativeMoney:
  definition result.protected_assets_value equals -$0.01
  assertion result.regional_exempt_assets_value = $0.00
```
