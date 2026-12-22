> Using Rioja_wealth_minimum

# Pruebas de CCAA_LA_RIOJA:2026:art-33

```catala
#[test]
declaration scope Test_RiojaWealthMinimum_1:
  output result scope Rioja_wealth_minimum.RiojaWealthMinimum

scope Test_RiojaWealthMinimum_1:
  assertion result.minimum_amount = $700,000.00
```
