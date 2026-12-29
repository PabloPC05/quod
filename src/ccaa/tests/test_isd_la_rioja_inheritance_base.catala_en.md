> Using Isd_la_rioja_inheritance_base

# W8-LR-03 · Pruebas del Coder · ISD 2026 · La Rioja · Sucesiones · alternativa estatal e incompatibilidad

```catala
#[test]
declaration scope Test_W8LR03_Coder_Regional:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice

scope Test_W8LR03_Coder_Regional:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $99.00

#[test]
declaration scope Test_W8LR03_Coder_State:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice

scope Test_W8LR03_Coder_State:
  definition result.regional_selected equals false
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $95.00

#[test]
declaration scope Test_W8LR03_Coder_Fallback:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice

scope Test_W8LR03_Coder_Fallback:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals false
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $95.00

#[test]
declaration scope Test_W8LR03_Coder_NoFallback:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice

scope Test_W8LR03_Coder_NoFallback:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals false
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $0.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $0.00

#[test]
declaration scope Test_W8LR03_Coder_Agrarian:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice

scope Test_W8LR03_Coder_Agrarian:
  definition result.regional_selected equals false
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals true
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $80.00

#[test]
declaration scope Test_W8LR03_Coder_Zero:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice

scope Test_W8LR03_Coder_Zero:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $0.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $0.00

#[test]
declaration scope Test_W8LR03_Coder_Cent:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice

scope Test_W8LR03_Coder_Cent:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $0.01
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
  assertion result.selection_valid = true
  assertion result.selected_reduction = $0.01

#[test]
declaration scope Test_W8LR03_Coder_Compatible:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceBase

scope Test_W8LR03_Coder_Compatible:
  definition result.taxable_base equals $100.00
  definition result.state_relationship_reduction equals $10.00
  definition result.state_disability_reduction equals $20.00
  definition result.life_insurance_reduction equals $30.00
  definition result.selected_asset_reductions equals $5.00
  definition result.other_compatible_reductions equals $4.00
  assertion result.reduced_taxable_base = $31.00

#[test]
declaration scope Test_W8LR03_Coder_Absorbed:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceBase

scope Test_W8LR03_Coder_Absorbed:
  definition result.taxable_base equals $69.00
  definition result.state_relationship_reduction equals $10.00
  definition result.state_disability_reduction equals $20.00
  definition result.life_insurance_reduction equals $30.00
  definition result.selected_asset_reductions equals $5.00
  definition result.other_compatible_reductions equals $4.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8LR03_Coder_SignedNet:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceBase

scope Test_W8LR03_Coder_SignedNet:
  definition result.taxable_base equals -$0.01
  definition result.state_relationship_reduction equals $10.00
  definition result.state_disability_reduction equals $20.00
  definition result.life_insurance_reduction equals $30.00
  definition result.selected_asset_reductions equals $5.00
  definition result.other_compatible_reductions equals $4.00
  assertion result.reduced_taxable_base = $0.00
```

## Entradas que deben fallar por aserción · ADR 083 §2

```catala
declaration scope Reject_W8LR03_Coder_NegativeRegional:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice

scope Reject_W8LR03_Coder_NegativeRegional:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals -$0.01
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals false
  definition result.agrarian_amount equals $80.00
```

```catala-test-cli
$ catala test-scope Reject_W8LR03_Coder_NegativeRegional --whole-program --message-format=gnu
src/ccaa/2026/la_rioja/isd_la_rioja_inheritance_base.catala_en.md:50.3-92: [ERROR] Assertion failed: -$0.01 ≱ $0.00
#return code 123#
```

## Doble selección · ADR 083 §§1 y 6

El backend `interpret` de Clerk comprueba el error y el código de salida de cada caso.
La ejecución debe fallar por conflicto entre las dos opciones incluso si fallan los requisitos autonómicos.

```catala
declaration scope Reject_W8LR03_Coder_DoubleSelection:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice

scope Reject_W8LR03_Coder_DoubleSelection:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals true
  definition result.agrarian_amount equals $80.00

declaration scope Reject_W8LR03_Coder_DoubleSelectionFailed:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice

scope Reject_W8LR03_Coder_DoubleSelectionFailed:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals false
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals true
  definition result.agrarian_amount equals $80.00
```

```catala-test-cli
$ catala test-scope Reject_W8LR03_Coder_DoubleSelection --whole-program --message-format=gnu
src/ccaa/2026/la_rioja/isd_la_rioja_inheritance_base.catala_en.md:57.56-71: [ERROR] During evaluation: conflict between multiple valid consequences for assigning the same variable.
#return code 123#
```

```catala-test-cli
$ catala test-scope Reject_W8LR03_Coder_DoubleSelectionFailed --whole-program --message-format=gnu
src/ccaa/2026/la_rioja/isd_la_rioja_inheritance_base.catala_en.md:57.77-98: [ERROR] During evaluation: conflict between multiple valid consequences for assigning the same variable.
#return code 123#
```
