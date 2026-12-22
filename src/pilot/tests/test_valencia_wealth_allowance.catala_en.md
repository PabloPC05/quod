> Using Valencia_wealth_allowance

# Pruebas de CCAA_COMUNITAT_VALENCIANA:2026:art-8

```catala
#[test]
declaration scope Test_ValenciaWealthAllowance_1:
  output result scope Valencia_wealth_allowance.ValenciaWealthAllowance

scope Test_ValenciaWealthAllowance_1:
  definition result.personal_obligation equals true
  definition result.habitual_residence_valencia equals true
  assertion result.applicable = true
  assertion result.exemption = $2,000,000.00

#[test]
declaration scope Test_ValenciaWealthAllowance_2:
  output result scope Valencia_wealth_allowance.ValenciaWealthAllowance

scope Test_ValenciaWealthAllowance_2:
  definition result.personal_obligation equals true
  definition result.habitual_residence_valencia equals false
  assertion result.applicable = false
  assertion result.exemption = $0.00

#[test]
declaration scope Test_ValenciaWealthAllowance_3:
  output result scope Valencia_wealth_allowance.ValenciaWealthAllowance

scope Test_ValenciaWealthAllowance_3:
  definition result.personal_obligation equals false
  definition result.habitual_residence_valencia equals true
  assertion result.applicable = false
  assertion result.exemption = $0.00

#[test]
declaration scope Test_ValenciaWealthAllowance_4:
  output result scope Valencia_wealth_allowance.ValenciaWealthAllowance

scope Test_ValenciaWealthAllowance_4:
  definition result.personal_obligation equals false
  definition result.habitual_residence_valencia equals false
  assertion result.applicable = false
  assertion result.exemption = $0.00
```
