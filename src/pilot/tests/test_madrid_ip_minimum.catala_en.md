> Using Madrid_ip_minimum

# Pruebas de CCAA_MADRID:2026:art-19

```catala
#[test]
declaration scope Test_MadridIpMinimum_1:
  output result scope Madrid_ip_minimum.MadridIpMinimum

scope Test_MadridIpMinimum_1:
  assertion result.regional_minimum_amount = $700,000.00
```
