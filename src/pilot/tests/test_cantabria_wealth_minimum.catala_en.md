> Using Cantabria_wealth_minimum

# Pruebas de CCAA_CANTABRIA:2026:art-3

```catala
#[test]
declaration scope Test_CantabriaWealthMinimum_1:
  output result scope Cantabria_wealth_minimum.CantabriaWealthMinimum

scope Test_CantabriaWealthMinimum_1:
  assertion result.minimum_amount = $700,000.00
```
