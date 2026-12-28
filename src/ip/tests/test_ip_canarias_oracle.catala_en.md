> Module Test_Ip_canarias_Oracle
> Using Ip_canarias

# Oracle ciego — W7-IPC-05

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_05_Parameters_Oracle:
  output result scope Ip_canarias.IpCanariasParameters

scope Test_W7_IPC_05_Parameters_Oracle:
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $700,000.00
  assertion result.regional_scale_approved = false
  assertion result.regional_scale_brackets = []


#[test]
declaration scope Test_W7_IPC_05_NegativeProtectedValue_Oracle:
  output result scope Ip_canarias.IpCanariasProtectedAssets

scope Test_W7_IPC_05_NegativeProtectedValue_Oracle:
  definition result.protected_assets_value equals -$1.00
  assertion result.regional_exempt_assets_value = $0.00


```
