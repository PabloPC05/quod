> Using Isd_castilla_y_leon_common

# W8-CL-01 · Pruebas del Coder · ISD 2026 · Castilla y León · Parejas, sustitución e incompatibilidades

```catala
#[test]
declaration scope Test_W8CL01_Coder_Years0:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonRegisteredPartner

scope Test_W8CL01_Coder_Years0:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 0
  assertion result.equivalent_spouse = false

#[test]
declaration scope Test_W8CL01_Coder_Years1:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonRegisteredPartner

scope Test_W8CL01_Coder_Years1:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 1
  assertion result.equivalent_spouse = false

#[test]
declaration scope Test_W8CL01_Coder_Years2:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonRegisteredPartner

scope Test_W8CL01_Coder_Years2:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 2
  assertion result.equivalent_spouse = true

#[test]
declaration scope Test_W8CL01_Coder_Years3:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonRegisteredPartner

scope Test_W8CL01_Coder_Years3:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 3
  assertion result.equivalent_spouse = true

#[test]
declaration scope Test_W8CL01_Coder_Unregistered:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonRegisteredPartner

scope Test_W8CL01_Coder_Unregistered:
  definition result.registered_partnership equals false
  definition result.cohabitation_years equals 2
  assertion result.equivalent_spouse = false

#[test]
declaration scope Test_W8CL01_Coder_NoOption:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice

scope Test_W8CL01_Coder_NoOption:
  definition result.farm_selected equals false
  definition result.business_selected equals false
  definition result.state_asset_selected equals false
  definition result.substantial_impairment equals false
  assertion result.selection_valid = true

#[test]
declaration scope Test_W8CL01_Coder_Farm:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice

scope Test_W8CL01_Coder_Farm:
  definition result.farm_selected equals true
  definition result.business_selected equals false
  definition result.state_asset_selected equals false
  definition result.substantial_impairment equals false
  assertion result.selection_valid = true

#[test]
declaration scope Test_W8CL01_Coder_Business:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice

scope Test_W8CL01_Coder_Business:
  definition result.farm_selected equals false
  definition result.business_selected equals true
  definition result.state_asset_selected equals false
  definition result.substantial_impairment equals false
  assertion result.selection_valid = true

#[test]
declaration scope Test_W8CL01_Coder_DoubleRegional:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice

scope Test_W8CL01_Coder_DoubleRegional:
  definition result.farm_selected equals true
  definition result.business_selected equals true
  definition result.state_asset_selected equals false
  definition result.substantial_impairment equals false
  assertion result.selection_valid = false

#[test]
declaration scope Test_W8CL01_Coder_FarmState:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice

scope Test_W8CL01_Coder_FarmState:
  definition result.farm_selected equals true
  definition result.business_selected equals false
  definition result.state_asset_selected equals true
  definition result.substantial_impairment equals false
  assertion result.selection_valid = false

#[test]
declaration scope Test_W8CL01_Coder_BusinessState:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice

scope Test_W8CL01_Coder_BusinessState:
  definition result.farm_selected equals false
  definition result.business_selected equals true
  definition result.state_asset_selected equals true
  definition result.substantial_impairment equals false
  assertion result.selection_valid = false

#[test]
declaration scope Test_W8CL01_Coder_Impairment:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice

scope Test_W8CL01_Coder_Impairment:
  definition result.farm_selected equals true
  definition result.business_selected equals false
  definition result.state_asset_selected equals false
  definition result.substantial_impairment equals true
  assertion result.selection_valid = false

#[test]
declaration scope Test_W8CL01_Coder_StateOnly:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice

scope Test_W8CL01_Coder_StateOnly:
  definition result.farm_selected equals false
  definition result.business_selected equals false
  definition result.state_asset_selected equals true
  definition result.substantial_impairment equals true
  assertion result.selection_valid = true

#[test]
declaration scope Test_W8CL01_Coder_January:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonBreach

scope Test_W8CL01_Coder_January:
  definition result.breach_date equals |2026-01-31|
  assertion result.supplementary_deadline = |2026-02-28|

#[test]
declaration scope Test_W8CL01_Coder_Leap:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonBreach

scope Test_W8CL01_Coder_Leap:
  definition result.breach_date equals |2028-01-31|
  assertion result.supplementary_deadline = |2028-02-29|

#[test]
declaration scope Test_W8CL01_Coder_YearEnd:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonBreach

scope Test_W8CL01_Coder_YearEnd:
  definition result.breach_date equals |2026-12-31|
  assertion result.supplementary_deadline = |2027-01-31|

#[test]
declaration scope Test_W8CL01_Coder_Midmonth:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonBreach

scope Test_W8CL01_Coder_Midmonth:
  definition result.breach_date equals |2026-05-14|
  assertion result.supplementary_deadline = |2026-06-14|
```

## Entradas que deben fallar por aserción · ADR 083 §2

Ejecutar cada ámbito `Reject_` por separado con `catala interpret --whole-program -s`.

```catala
declaration scope Reject_W8CL01_Coder_NegativeYears:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonRegisteredPartner

scope Reject_W8CL01_Coder_NegativeYears:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals -1
```
