> Using Isd_castilla_y_leon_common

# W8-CL-01 · ISD 2026 · Castilla y León · Parejas, sustitución e incompatibilidades

La convivencia estable de dos años exige inscripción en Castilla y León o un registro análogo de la UE o del EEE. El expediente acredita el registro y los años inmediatamente anteriores al devengo.

```catala
#[test]
declaration scope Test_W8CL01_Registered0Years_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonRegisteredPartner
scope Test_W8CL01_Registered0Years_Oracle:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 0
  assertion result.equivalent_spouse = false
```

```catala
#[test]
declaration scope Test_W8CL01_Registered1Years_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonRegisteredPartner
scope Test_W8CL01_Registered1Years_Oracle:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 1
  assertion result.equivalent_spouse = false
```

```catala
#[test]
declaration scope Test_W8CL01_Registered2Years_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonRegisteredPartner
scope Test_W8CL01_Registered2Years_Oracle:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 2
  assertion result.equivalent_spouse = true
```

```catala
#[test]
declaration scope Test_W8CL01_Registered3Years_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonRegisteredPartner
scope Test_W8CL01_Registered3Years_Oracle:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 3
  assertion result.equivalent_spouse = true
```

```catala
#[test]
declaration scope Test_W8CL01_Unregistered_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonRegisteredPartner
scope Test_W8CL01_Unregistered_Oracle:
  definition result.registered_partnership equals false
  definition result.cohabitation_years equals 3
  assertion result.equivalent_spouse = false
```

## Artículo 22.2 · Opciones para una misma adquisición

```catala
#[test]
declaration scope Test_W8CL01_NoClaim_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice
scope Test_W8CL01_NoClaim_Oracle:
  definition result.farm_selected equals false
  definition result.business_selected equals false
  definition result.state_asset_selected equals false
  definition result.substantial_impairment equals false
  assertion result.selection_valid = true
```

```catala
#[test]
declaration scope Test_W8CL01_Farm_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice
scope Test_W8CL01_Farm_Oracle:
  definition result.farm_selected equals true
  definition result.business_selected equals false
  definition result.state_asset_selected equals false
  definition result.substantial_impairment equals false
  assertion result.selection_valid = true
```

```catala
#[test]
declaration scope Test_W8CL01_Business_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice
scope Test_W8CL01_Business_Oracle:
  definition result.farm_selected equals false
  definition result.business_selected equals true
  definition result.state_asset_selected equals false
  definition result.substantial_impairment equals false
  assertion result.selection_valid = true
```

```catala
#[test]
declaration scope Test_W8CL01_State_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice
scope Test_W8CL01_State_Oracle:
  definition result.farm_selected equals false
  definition result.business_selected equals false
  definition result.state_asset_selected equals true
  definition result.substantial_impairment equals false
  assertion result.selection_valid = true
```

```catala
#[test]
declaration scope Test_W8CL01_FarmAndBusiness_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice
scope Test_W8CL01_FarmAndBusiness_Oracle:
  definition result.farm_selected equals true
  definition result.business_selected equals true
  definition result.state_asset_selected equals false
  definition result.substantial_impairment equals false
  assertion result.selection_valid = false
```

```catala
#[test]
declaration scope Test_W8CL01_FarmAndState_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice
scope Test_W8CL01_FarmAndState_Oracle:
  definition result.farm_selected equals true
  definition result.business_selected equals false
  definition result.state_asset_selected equals true
  definition result.substantial_impairment equals false
  assertion result.selection_valid = false
```

```catala
#[test]
declaration scope Test_W8CL01_BusinessAndState_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice
scope Test_W8CL01_BusinessAndState_Oracle:
  definition result.farm_selected equals false
  definition result.business_selected equals true
  definition result.state_asset_selected equals true
  definition result.substantial_impairment equals false
  assertion result.selection_valid = false
```

```catala
#[test]
declaration scope Test_W8CL01_AllThree_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice
scope Test_W8CL01_AllThree_Oracle:
  definition result.farm_selected equals true
  definition result.business_selected equals true
  definition result.state_asset_selected equals true
  definition result.substantial_impairment equals false
  assertion result.selection_valid = false
```

```catala
#[test]
declaration scope Test_W8CL01_FarmLoss_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice
scope Test_W8CL01_FarmLoss_Oracle:
  definition result.farm_selected equals true
  definition result.business_selected equals false
  definition result.state_asset_selected equals false
  definition result.substantial_impairment equals true
  assertion result.selection_valid = false
```

```catala
#[test]
declaration scope Test_W8CL01_BusinessLoss_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonInheritanceChoice
scope Test_W8CL01_BusinessLoss_Oracle:
  definition result.farm_selected equals false
  definition result.business_selected equals true
  definition result.state_asset_selected equals false
  definition result.substantial_impairment equals true
  assertion result.selection_valid = false
```

## Artículo 22.3 · Un mes de fecha a fecha con ajuste al último día

```catala
#[test]
declaration scope Test_W8CL01_January27_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonBreach
scope Test_W8CL01_January27_Oracle:
  definition result.breach_date equals |2026-01-27|
  assertion result.supplementary_deadline = |2026-02-27|
```

```catala
#[test]
declaration scope Test_W8CL01_January28_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonBreach
scope Test_W8CL01_January28_Oracle:
  definition result.breach_date equals |2026-01-28|
  assertion result.supplementary_deadline = |2026-02-28|
```

```catala
#[test]
declaration scope Test_W8CL01_January29_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonBreach
scope Test_W8CL01_January29_Oracle:
  definition result.breach_date equals |2026-01-29|
  assertion result.supplementary_deadline = |2026-02-28|
```

```catala
#[test]
declaration scope Test_W8CL01_JanuaryEnd_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonBreach
scope Test_W8CL01_JanuaryEnd_Oracle:
  definition result.breach_date equals |2026-01-31|
  assertion result.supplementary_deadline = |2026-02-28|
```

```catala
#[test]
declaration scope Test_W8CL01_LeapYear_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonBreach
scope Test_W8CL01_LeapYear_Oracle:
  definition result.breach_date equals |2028-01-31|
  assertion result.supplementary_deadline = |2028-02-29|
```

```catala
#[test]
declaration scope Test_W8CL01_YearEnd_Oracle:
  output result scope Isd_castilla_y_leon_common.IsdCastillaYLeonBreach
scope Test_W8CL01_YearEnd_Oracle:
  definition result.breach_date equals |2026-12-31|
  assertion result.supplementary_deadline = |2027-01-31|
```
