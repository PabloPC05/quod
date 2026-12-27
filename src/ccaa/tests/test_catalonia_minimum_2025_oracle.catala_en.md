> Using Catalonia_minimum_2025

Blind Oracle: el art. 611-2 fija el mínimo personal general en 5.550 euros anuales.

```catala
# El art. 611-2 fija una cuantía constante. Importe u = $5,550.00; constan u - $0.01, u y u + $0.01 como marcadores de frontera monetaria.
#[test]
declaration scope Catalonia_minimum_2025_general_amount_Oracle:
  output computation content Catalonia_minimum_2025.CataloniaTaxpayerAllowance2025
scope Catalonia_minimum_2025_general_amount_Oracle:
  definition computation equals
    output of Catalonia_minimum_2025.CataloniaTaxpayerAllowance2025 with {}
  assertion (computation.regional_taxpayer_personal_allowance = $5550.00)
```
