> Using Isd_canarias_inheritance_base

# W8-CA-08 · Oracle · Sucesiones · selección por porción y cierre

BOC-j-2009-90008, arts. 19. ADR 083, §§ 1, 2 y 7.

Sólo se selecciona una reducción por porción. El ejemplo de liquidación resta 23.125, 72.000, 23.150, 40.000, 500 y 225 € a 200.000 €. El neto estatal conserva su signo al entrar y la base liquidable tiene suelo cero.

## Elección sobre una misma porción

```catala
#[test]
declaration scope Test_W8_CA_08_Regional_Oracle:
  output result scope Isd_canarias_inheritance_base.IsdCanariasAssetChoice
scope Test_W8_CA_08_Regional_Oracle:
  definition result.regional_asset_reduction equals $990.00
  definition result.state_asset_reduction equals $950.00
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_asset_reduction = $990.00

#[test]
declaration scope Test_W8_CA_08_State_Oracle:
  output result scope Isd_canarias_inheritance_base.IsdCanariasAssetChoice
scope Test_W8_CA_08_State_Oracle:
  definition result.regional_asset_reduction equals $900.00
  definition result.state_asset_reduction equals $950.00
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_asset_reduction = $950.00

#[test]
declaration scope Test_W8_CA_08_StateOnly_Oracle:
  output result scope Isd_canarias_inheritance_base.IsdCanariasAssetChoice
scope Test_W8_CA_08_StateOnly_Oracle:
  definition result.regional_asset_reduction equals $0.00
  definition result.state_asset_reduction equals $950.00
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_asset_reduction = $950.00

#[test]
declaration scope Test_W8_CA_08_StateTie_Oracle:
  output result scope Isd_canarias_inheritance_base.IsdCanariasAssetChoice
scope Test_W8_CA_08_StateTie_Oracle:
  definition result.regional_asset_reduction equals $950.00
  definition result.state_asset_reduction equals $950.00
  definition result.state_preferred_on_tie equals true
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_asset_reduction = $950.00

#[test]
declaration scope Test_W8_CA_08_RegionalTie_Oracle:
  output result scope Isd_canarias_inheritance_base.IsdCanariasAssetChoice
scope Test_W8_CA_08_RegionalTie_Oracle:
  definition result.regional_asset_reduction equals $950.00
  definition result.state_asset_reduction equals $950.00
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_asset_reduction = $950.00

#[test]
declaration scope Test_W8_CA_08_AlreadyClaimed_Oracle:
  output result scope Isd_canarias_inheritance_base.IsdCanariasAssetChoice
scope Test_W8_CA_08_AlreadyClaimed_Oracle:
  definition result.regional_asset_reduction equals $990.00
  definition result.state_asset_reduction equals $950.00
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals true
  assertion result.selected_asset_reduction = $0.00
```

## Base individual y reducciones compatibles

```catala
#[test]
declaration scope Test_W8_CA_08_Negative_Oracle:
  output result scope Isd_canarias_inheritance_base.IsdCanariasInheritanceBase
scope Test_W8_CA_08_Negative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.relationship_reduction equals $0.00
  definition result.selected_personal_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.selected_asset_reductions equals $0.00
  definition result.successive_transfer_reductions equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8_CA_08_Zero_Oracle:
  output result scope Isd_canarias_inheritance_base.IsdCanariasInheritanceBase
scope Test_W8_CA_08_Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_reduction equals $0.00
  definition result.selected_personal_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.selected_asset_reductions equals $0.00
  definition result.successive_transfer_reductions equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8_CA_08_Cent_Oracle:
  output result scope Isd_canarias_inheritance_base.IsdCanariasInheritanceBase
scope Test_W8_CA_08_Cent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.relationship_reduction equals $0.00
  definition result.selected_personal_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.selected_asset_reductions equals $0.00
  definition result.successive_transfer_reductions equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.reduced_taxable_base = $0.01

#[test]
declaration scope Test_W8_CA_08_Exhausted_Oracle:
  output result scope Isd_canarias_inheritance_base.IsdCanariasInheritanceBase
scope Test_W8_CA_08_Exhausted_Oracle:
  definition result.taxable_base equals $9,300.00
  definition result.relationship_reduction equals $9,300.00
  definition result.selected_personal_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.selected_asset_reductions equals $0.00
  definition result.successive_transfer_reductions equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8_CA_08_Insufficient_Oracle:
  output result scope Isd_canarias_inheritance_base.IsdCanariasInheritanceBase
scope Test_W8_CA_08_Insufficient_Oracle:
  definition result.taxable_base equals $9,299.99
  definition result.relationship_reduction equals $9,300.00
  definition result.selected_personal_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.selected_asset_reductions equals $0.00
  definition result.successive_transfer_reductions equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8_CA_08_AllComponents_Oracle:
  output result scope Isd_canarias_inheritance_base.IsdCanariasInheritanceBase
scope Test_W8_CA_08_AllComponents_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_reduction equals $23,125.00
  definition result.selected_personal_reduction equals $72,000.00
  definition result.life_insurance_reduction equals $23,150.00
  definition result.selected_asset_reductions equals $40,000.00
  definition result.successive_transfer_reductions equals $500.00
  definition result.other_compatible_reductions equals $225.00
  assertion result.reduced_taxable_base = $41,000.00
```
