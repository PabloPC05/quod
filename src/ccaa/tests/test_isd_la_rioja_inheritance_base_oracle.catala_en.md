> Using Isd_la_rioja_inheritance_base

# W8-LR-03 · ISD 2026 · La Rioja · Sucesiones · alternativa estatal e incompatibilidad

La opción autonómica excluye la agraria y la del artículo 20.2.c LISD para el mismo activo, con recuperación de la estatal acreditada si falla la propia. El plazo de comunicación de treinta días hábiles queda a cargo del expediente, sin entrada de días en este contrato.

```catala
#[test]
declaration scope Test_W8LR03_Regional_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice
scope Test_W8LR03_Regional_Oracle:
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
declaration scope Test_W8LR03_State_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice
scope Test_W8LR03_State_Oracle:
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
declaration scope Test_W8LR03_Recovered_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice
scope Test_W8LR03_Recovered_Oracle:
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
declaration scope Test_W8LR03_NoFallback_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice
scope Test_W8LR03_NoFallback_Oracle:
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
declaration scope Test_W8LR03_Agrarian_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice
scope Test_W8LR03_Agrarian_Oracle:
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
declaration scope Test_W8LR03_Zero_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice
scope Test_W8LR03_Zero_Oracle:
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
declaration scope Test_W8LR03_Cent_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice
scope Test_W8LR03_Cent_Oracle:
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
declaration scope Test_W8LR03_OneEuroAsset_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice
scope Test_W8LR03_OneEuroAsset_Oracle:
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

## Base liquidable · Clasificación de conceptos y mínimo cero

```catala
#[test]
declaration scope Test_W8LR03_BaseLoss_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceBase
scope Test_W8LR03_BaseLoss_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.selected_asset_reductions equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8LR03_BaseZero_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceBase
scope Test_W8LR03_BaseZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.selected_asset_reductions equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8LR03_BaseCent_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceBase
scope Test_W8LR03_BaseCent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.selected_asset_reductions equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.reduced_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8LR03_BaseBelow_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceBase
scope Test_W8LR03_BaseBelow_Oracle:
  definition result.taxable_base equals $14,999.99
  definition result.state_relationship_reduction equals $1,000.00
  definition result.state_disability_reduction equals $2,000.00
  definition result.life_insurance_reduction equals $3,000.00
  definition result.selected_asset_reductions equals $4,000.00
  definition result.other_compatible_reductions equals $5,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8LR03_BaseAt_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceBase
scope Test_W8LR03_BaseAt_Oracle:
  definition result.taxable_base equals $15,000.00
  definition result.state_relationship_reduction equals $1,000.00
  definition result.state_disability_reduction equals $2,000.00
  definition result.life_insurance_reduction equals $3,000.00
  definition result.selected_asset_reductions equals $4,000.00
  definition result.other_compatible_reductions equals $5,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8LR03_BaseAbove_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceBase
scope Test_W8LR03_BaseAbove_Oracle:
  definition result.taxable_base equals $15,000.01
  definition result.state_relationship_reduction equals $1,000.00
  definition result.state_disability_reduction equals $2,000.00
  definition result.life_insurance_reduction equals $3,000.00
  definition result.selected_asset_reductions equals $4,000.00
  definition result.other_compatible_reductions equals $5,000.00
  assertion result.reduced_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8LR03_BaseSurplus_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceBase
scope Test_W8LR03_BaseSurplus_Oracle:
  definition result.taxable_base equals $40,000.00
  definition result.state_relationship_reduction equals $1,000.00
  definition result.state_disability_reduction equals $2,000.00
  definition result.life_insurance_reduction equals $3,000.00
  definition result.selected_asset_reductions equals $4,000.00
  definition result.other_compatible_reductions equals $5,000.00
  assertion result.reduced_taxable_base = $25,000.00
```

## Doble selección · ADR 083 §§1 y 6

El backend `interpret` de Clerk comprueba el error y el código de salida de cada caso.
La ejecución debe fallar por conflicto entre las dos opciones incluso si ambos importes son cero.

```catala
declaration scope Reject_W8LR03_Incompatible_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice
scope Reject_W8LR03_Incompatible_Oracle:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $99.00
  definition result.eligible_state_amount equals $95.00
  definition result.agrarian_relief_selected equals true
  definition result.agrarian_amount equals $85.00

declaration scope Reject_W8LR03_IncompatibleZero_Oracle:
  output result scope Isd_la_rioja_inheritance_base.IsdLaRiojaInheritanceChoice
scope Reject_W8LR03_IncompatibleZero_Oracle:
  definition result.regional_selected equals true
  definition result.regional_requirements_met equals true
  definition result.regional_amount equals $0.00
  definition result.eligible_state_amount equals $0.00
  definition result.agrarian_relief_selected equals true
  definition result.agrarian_amount equals $0.00
```

```catala-test-cli
$ catala test-scope Reject_W8LR03_Incompatible_Oracle --whole-program --message-format=gnu
src/ccaa/2026/la_rioja/isd_la_rioja_inheritance_base.catala_en.md:57.56-71: [ERROR] During evaluation: conflict between multiple valid consequences for assigning the same variable.
#return code 123#
```

```catala-test-cli
$ catala test-scope Reject_W8LR03_IncompatibleZero_Oracle --whole-program --message-format=gnu
src/ccaa/2026/la_rioja/isd_la_rioja_inheritance_base.catala_en.md:57.56-71: [ERROR] During evaluation: conflict between multiple valid consequences for assigning the same variable.
#return code 123#
```
