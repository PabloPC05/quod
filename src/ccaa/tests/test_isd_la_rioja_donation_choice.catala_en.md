> Using Isd_la_rioja_donation_choice

# W8-LR-06 · Pruebas del Coder · ISD 2026 · La Rioja · Donaciones · elección y recuperación estatal

```catala
#[test]
declaration scope Test_W8LR06_Coder_Regional:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice

scope Test_W8LR06_Coder_Regional:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $99.00

#[test]
declaration scope Test_W8LR06_Coder_State:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice

scope Test_W8LR06_Coder_State:
  definition result.regional_selected equals false
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $95.00

#[test]
declaration scope Test_W8LR06_Coder_Fallback:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice

scope Test_W8LR06_Coder_Fallback:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals false
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $95.00

#[test]
declaration scope Test_W8LR06_Coder_NoFallback:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice

scope Test_W8LR06_Coder_NoFallback:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals false
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $0.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $0.00

#[test]
declaration scope Test_W8LR06_Coder_Agrarian:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice

scope Test_W8LR06_Coder_Agrarian:
  definition result.regional_selected equals false
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals true
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $80.00

#[test]
declaration scope Test_W8LR06_Coder_Zero:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice

scope Test_W8LR06_Coder_Zero:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $0.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $0.00

#[test]
declaration scope Test_W8LR06_Coder_Cent:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice

scope Test_W8LR06_Coder_Cent:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $0.01
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $0.01
```

## Entradas que deben fallar por aserción · ADR 083 §2

```catala
declaration scope Reject_W8LR06_Coder_NegativeRegional:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice

scope Reject_W8LR06_Coder_NegativeRegional:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals -$0.01
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
```

```catala-test-cli
$ catala test-scope Reject_W8LR06_Coder_NegativeRegional --whole-program --message-format=gnu
src/ccaa/2026/la_rioja/isd_la_rioja_donation_choice.catala_en.md:41.3-92: [ERROR] Assertion failed: -$0.01 ≱ $0.00
#return code 123#
```

## Doble selección · ADR 083 §§1 y 6

El backend `interpret` de Clerk comprueba el error y el código de salida de cada caso.
La ejecución debe fallar por conflicto entre las dos opciones incluso si fallan los requisitos autonómicos.

```catala
declaration scope Reject_W8LR06_Coder_DoubleSelection:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice

scope Reject_W8LR06_Coder_DoubleSelection:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals true
  definition result.agrarian_amount equals $80.00

declaration scope Reject_W8LR06_Coder_DoubleSelectionFailed:
  output result scope Isd_la_rioja_donation_choice.IsdLaRiojaDonationChoice

scope Reject_W8LR06_Coder_DoubleSelectionFailed:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals false
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals true
  definition result.agrarian_amount equals $80.00
```

```catala-test-cli
$ catala test-scope Reject_W8LR06_Coder_DoubleSelection --whole-program --message-format=gnu
src/ccaa/2026/la_rioja/isd_la_rioja_donation_choice.catala_en.md:48.56-71: [ERROR] During evaluation: conflict between multiple valid consequences for assigning the same variable.
#return code 123#
```

```catala-test-cli
$ catala test-scope Reject_W8LR06_Coder_DoubleSelectionFailed --whole-program --message-format=gnu
src/ccaa/2026/la_rioja/isd_la_rioja_donation_choice.catala_en.md:48.77-98: [ERROR] During evaluation: conflict between multiple valid consequences for assigning the same variable.
#return code 123#
```
