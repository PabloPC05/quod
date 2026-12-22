> Using Canarias_wealth_allowance

# Pruebas de CCAA_CANARIAS:2026:art-29

```catala
#[test]
declaration scope Test_CanariasWealthAllowance_1:
  output result scope Canarias_wealth_allowance.CanariasWealthAllowance

scope Test_CanariasWealthAllowance_1:
  definition result.personal_obligation equals false
  assertion result.applicable = false
  assertion result.exemption = $0.00

#[test]
declaration scope Test_CanariasWealthAllowance_2:
  output result scope Canarias_wealth_allowance.CanariasWealthAllowance

scope Test_CanariasWealthAllowance_2:
  definition result.personal_obligation equals true
  assertion result.applicable = true
  assertion result.exemption = $700,000.00
```
