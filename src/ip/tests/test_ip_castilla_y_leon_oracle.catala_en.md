> Module Test_Ip_castilla_y_leon_Oracle
> Using Ip_castilla_y_leon

# Oracle ciego — W7-IPC-08

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_08_Parameters_Oracle:
  output result scope Ip_castilla_y_leon.IpCastillaYLeonParameters

scope Test_W7_IPC_08_Parameters_Oracle:
  assertion result.regional_minimum_approved = false
  assertion result.regional_minimum_amount = $0.00
  assertion result.regional_scale_approved = false
  assertion result.regional_scale_brackets = []


#[test]
declaration scope Test_W7_IPC_08_NegativeProtectedValue_Oracle:
  output result scope Ip_castilla_y_leon.IpCastillaYLeonProtectedAssets

scope Test_W7_IPC_08_NegativeProtectedValue_Oracle:
  definition result.protected_assets_value equals -$1.00
  assertion result.regional_exempt_assets_value = $0.00


```
