> Using Isd_la_rioja_donation_choice

# W8-LR-06 · ISD 2026 · La Rioja · Donaciones · elección y recuperación estatal

La opción autonómica excluye la agraria y la del artículo 20.6 LISD para el mismo activo, con recuperación de la estatal acreditada si falla la propia. El plazo de comunicación de treinta días hábiles queda a cargo del expediente, sin entrada de días en este contrato.

```catala
#[test]
declaration scope Test_W8LR06_Regional_Oracle:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice
scope Test_W8LR06_Regional_Oracle:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $0.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8LR06_State_Oracle:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice
scope Test_W8LR06_State_Oracle:
  definition result.regional_selected equals false
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $0.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $95.00
```

```catala
#[test]
declaration scope Test_W8LR06_Recovered_Oracle:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice
scope Test_W8LR06_Recovered_Oracle:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals false
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $0.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $95.00
```

```catala
#[test]
declaration scope Test_W8LR06_NoFallback_Oracle:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice
scope Test_W8LR06_NoFallback_Oracle:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals false
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $0.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $0.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR06_Agrarian_Oracle:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice
scope Test_W8LR06_Agrarian_Oracle:
  definition result.regional_selected equals false
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals true
  definition result.agrarian_amount equals $85.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $85.00
```

```catala
#[test]
declaration scope Test_W8LR06_Zero_Oracle:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice
scope Test_W8LR06_Zero_Oracle:
  definition result.regional_selected equals false
  definition result.regional_requirements_met equals false
  definition result.regional_amount equals $0.00
  definition result.eligible_state_amount equals $0.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $0.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR06_Cent_Oracle:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice
scope Test_W8LR06_Cent_Oracle:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $0.01
  definition result.eligible_state_amount equals $0.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $0.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8LR06_OneEuroAsset_Oracle:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice
scope Test_W8LR06_OneEuroAsset_Oracle:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $0.99
  definition result.eligible_state_amount equals $0.95
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $0.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $0.99
  assertion result.selected_reduction - $1.00 = -$0.01
```

## Doble selección · ADR 083 §§1 y 6

El backend `interpret` de Clerk comprueba el error y el código de salida de cada caso.
La ejecución debe fallar por conflicto entre las dos opciones incluso si ambos importes son cero.

```catala
declaration scope Reject_W8LR06_Incompatible_Oracle:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice
scope Reject_W8LR06_Incompatible_Oracle:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals true
  definition result.agrarian_amount equals $85.00

declaration scope Reject_W8LR06_IncompatibleZero_Oracle:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice
scope Reject_W8LR06_IncompatibleZero_Oracle:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $0.00
  definition result.eligible_state_amount equals $0.00
  definition result.agrarian_relief_selected equals true
  definition result.agrarian_amount equals $0.00
```

```catala-test-cli
$ catala test-scope Reject_W8LR06_Incompatible_Oracle --whole-program --message-format=gnu
src/ccaa/2026/la_rioja/isd_la_rioja_donation_choice.catala_en.md:48.56-71: [ERROR] During evaluation: conflict between multiple valid consequences for assigning the same variable.
#return code 123#
```

```catala-test-cli
$ catala test-scope Reject_W8LR06_IncompatibleZero_Oracle --whole-program --message-format=gnu
src/ccaa/2026/la_rioja/isd_la_rioja_donation_choice.catala_en.md:48.56-71: [ERROR] During evaluation: conflict between multiple valid consequences for assigning the same variable.
#return code 123#
```
