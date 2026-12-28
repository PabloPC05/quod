> Using Ip_canarias
> Using Fiscal_types
> Using Fiscal_math

# Tests (Coder) — W7-IPC-05 — Ip_canarias

```catala

#[test]
declaration scope Test_Ip_canarias_Boundary_0:
  output result scope Ip_canarias.IpCanariasProtectedAssets

scope Test_Ip_canarias_Boundary_0:
  definition result.protected_assets_value equals $0.00
  assertion result.regional_exempt_assets_value = $0.00

#[test]
declaration scope Test_Ip_canarias_Boundary_1:
  output result scope Ip_canarias.IpCanariasProtectedAssets

scope Test_Ip_canarias_Boundary_1:
  definition result.protected_assets_value equals $0.01
  assertion result.regional_exempt_assets_value = $0.01

#[test]
declaration scope Test_Ip_canarias_Boundary_2:
  output result scope Ip_canarias.IpCanariasProtectedAssets

scope Test_Ip_canarias_Boundary_2:
  definition result.protected_assets_value equals $699,999.99
  assertion result.regional_exempt_assets_value = $699,999.99

#[test]
declaration scope Test_Ip_canarias_Boundary_3:
  output result scope Ip_canarias.IpCanariasProtectedAssets

scope Test_Ip_canarias_Boundary_3:
  definition result.protected_assets_value equals $700,000.00
  assertion result.regional_exempt_assets_value = $700,000.00

#[test]
declaration scope Test_Ip_canarias_Boundary_4:
  output result scope Ip_canarias.IpCanariasProtectedAssets

scope Test_Ip_canarias_Boundary_4:
  definition result.protected_assets_value equals $700,000.01
  assertion result.regional_exempt_assets_value = $700,000.01

#[test]
declaration scope Test_Ip_canarias_NegativeMoney:
  output result scope Ip_canarias.IpCanariasProtectedAssets

scope Test_Ip_canarias_NegativeMoney:
  definition result.protected_assets_value equals -$0.01
  assertion result.regional_exempt_assets_value = $0.00
```
