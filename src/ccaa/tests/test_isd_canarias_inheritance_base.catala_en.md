> Using Isd_canarias_inheritance_base

# W8-CA-08 · Coder · ADR 083 · ISD 2026 · Canarias · Sucesiones · selección por porción y cierre

```catala
#[test]
declaration scope Test_CA08_Regional:
  output result scope Isd_canarias_inheritance_base.IsdCanariasAssetChoice

scope Test_CA08_Regional:
  definition result.regional_asset_reduction equals $99.00
  definition result.state_asset_reduction equals $95.00
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_asset_reduction = $99.00

#[test]
declaration scope Test_CA08_State:
  output result scope Isd_canarias_inheritance_base.IsdCanariasAssetChoice

scope Test_CA08_State:
  definition result.regional_asset_reduction equals $0.00
  definition result.state_asset_reduction equals $95.00
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_asset_reduction = $95.00

#[test]
declaration scope Test_CA08_Tie:
  output result scope Isd_canarias_inheritance_base.IsdCanariasAssetChoice

scope Test_CA08_Tie:
  definition result.regional_asset_reduction equals $95.00
  definition result.state_asset_reduction equals $95.00
  definition result.state_preferred_on_tie equals true
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_asset_reduction = $95.00

#[test]
declaration scope Test_CA08_Incompatible:
  output result scope Isd_canarias_inheritance_base.IsdCanariasAssetChoice

scope Test_CA08_Incompatible:
  definition result.regional_asset_reduction equals $99.00
  definition result.state_asset_reduction equals $95.00
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals true
  assertion result.selected_asset_reduction = $0.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA08_NegativeReduction.
declaration scope Reject_CA08_NegativeReduction:
  output result scope Isd_canarias_inheritance_base.IsdCanariasAssetChoice

scope Reject_CA08_NegativeReduction:
  definition result.regional_asset_reduction equals $99.00
  definition result.state_asset_reduction equals -$0.01
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false

#[test]
declaration scope Test_CA08_Negative:
  output result scope Isd_canarias_inheritance_base.IsdCanariasInheritanceBase

scope Test_CA08_Negative:
  definition result.taxable_base equals -$0.01
  definition result.relationship_reduction equals $0.00
  definition result.selected_personal_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.selected_asset_reductions equals $0.00
  definition result.successive_transfer_reductions equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_CA08_Zero:
  output result scope Isd_canarias_inheritance_base.IsdCanariasInheritanceBase

scope Test_CA08_Zero:
  definition result.taxable_base equals $0.00
  definition result.relationship_reduction equals $0.00
  definition result.selected_personal_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.selected_asset_reductions equals $0.00
  definition result.successive_transfer_reductions equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_CA08_Cent:
  output result scope Isd_canarias_inheritance_base.IsdCanariasInheritanceBase

scope Test_CA08_Cent:
  definition result.taxable_base equals $0.01
  definition result.relationship_reduction equals $0.00
  definition result.selected_personal_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.selected_asset_reductions equals $0.00
  definition result.successive_transfer_reductions equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.reduced_taxable_base = $0.01

#[test]
declaration scope Test_CA08_Combined:
  output result scope Isd_canarias_inheritance_base.IsdCanariasInheritanceBase

scope Test_CA08_Combined:
  definition result.taxable_base equals $100.00
  definition result.relationship_reduction equals $10.00
  definition result.selected_personal_reduction equals $11.00
  definition result.life_insurance_reduction equals $12.00
  definition result.selected_asset_reductions equals $13.00
  definition result.successive_transfer_reductions equals $14.00
  definition result.other_compatible_reductions equals $1.00
  assertion result.reduced_taxable_base = $39.00

#[test]
declaration scope Test_CA08_Exhausted:
  output result scope Isd_canarias_inheritance_base.IsdCanariasInheritanceBase

scope Test_CA08_Exhausted:
  definition result.taxable_base equals $100.00
  definition result.relationship_reduction equals $101.00
  definition result.selected_personal_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.selected_asset_reductions equals $0.00
  definition result.successive_transfer_reductions equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.reduced_taxable_base = $0.00
```
