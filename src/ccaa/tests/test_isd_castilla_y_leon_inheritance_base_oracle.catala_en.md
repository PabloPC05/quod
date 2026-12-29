> Using Isd_castilla_y_leon_inheritance_base
> Using Isd_state_tariff_and_tax
> Using Fiscal_types

# W8-CL-04 · ISD 2026 · Castilla y León · Sucesiones · reducciones personales y complemento

La mejora sustituye el parentesco en I y II y la discapacidad se acumula por banda acreditada. El complemento hasta 400.000 € descuenta una sola vez cada concepto compatible y nunca es negativo.

```catala
#[test]
declaration scope Test_W8CL04_Loss_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Loss_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 40
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CL04_Zero_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 40
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CL04_Cent_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Cent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 40
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
```

## Artículos 12 y 13 · Bandas de discapacidad y años que faltan hasta los 21

```catala
#[test]
declaration scope Test_W8CL04_Newborn_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Newborn_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 0
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $186,000.00
  assertion result.variable_reduction = $214,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_Age19_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Age19_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 19
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $72,000.00
  assertion result.variable_reduction = $328,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_Age20_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Age20_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 20
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $66,000.00
  assertion result.variable_reduction = $334,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_Age21_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Age21_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $340,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_Age22_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Age22_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 22
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $340,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_Disability32_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Disability32_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 44
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $340,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_Disability33_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Disability33_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.completed_age equals 44
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $125,000.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $215,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_Disability34_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Disability34_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.completed_age equals 44
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $125,000.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $215,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_Disability64_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Disability64_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.completed_age equals 44
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $125,000.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $215,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_Disability65_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Disability65_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.completed_age equals 44
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $225,000.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $115,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_Disability66_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_Disability66_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.completed_age equals 44
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $225,000.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $115,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_StateGroupIII_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_StateGroupIII_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.completed_age equals 50
  definition result.state_relationship_reduction equals $7,993.46
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $125,000.00
  assertion result.relationship_reduction = $7,993.46
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $67,006.54
```

```catala
#[test]
declaration scope Test_W8CL04_AllComponents_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_AllComponents_Oracle:
  definition result.taxable_base equals $600,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.completed_age equals 20
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $1,000.00
  definition result.remaining_state_reductions equals $20,000.00
  definition result.cultural_reduction equals $30,000.00
  definition result.compensation_reduction equals $40,000.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $60,000.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $125,000.00
  assertion result.relationship_reduction = $66,000.00
  assertion result.variable_reduction = $58,000.00
  assertion result.reduced_taxable_base = $200,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_VictimExceedsBase_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_VictimExceedsBase_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 50
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $99,000.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $241,000.00
  assertion result.reduced_taxable_base = $0.00
```

## Agotamiento de la base y del complemento variable

```catala
#[test]
declaration scope Test_W8CL04_BelowFloor_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_BelowFloor_Oracle:
  definition result.taxable_base equals $399,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $340,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CL04_AtFloor_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_AtFloor_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $340,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CL04_AboveFloor_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_AboveFloor_Oracle:
  definition result.taxable_base equals $400,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $340,000.00
  assertion result.reduced_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8CL04_BelowComplement_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_BelowComplement_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $339,999.99
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $0.01
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_AtComplement_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_AtComplement_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $340,000.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_AboveComplement_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_AboveComplement_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $340,000.01
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $99,999.99
```

```catala
#[test]
declaration scope Test_W8CL04_ModerateBelow_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_ModerateBelow_Oracle:
  definition result.taxable_base equals $124,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.completed_age equals 41
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $125,000.00
  assertion result.relationship_reduction = $0.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CL04_ModerateAt_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_ModerateAt_Oracle:
  definition result.taxable_base equals $125,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.completed_age equals 41
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $125,000.00
  assertion result.relationship_reduction = $0.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CL04_ModerateAbove_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_ModerateAbove_Oracle:
  definition result.taxable_base equals $125,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.completed_age equals 41
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $125,000.00
  assertion result.relationship_reduction = $0.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8CL04_SevereBelow_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_SevereBelow_Oracle:
  definition result.taxable_base equals $224,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.completed_age equals 41
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $225,000.00
  assertion result.relationship_reduction = $0.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CL04_SevereAt_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_SevereAt_Oracle:
  definition result.taxable_base equals $225,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.completed_age equals 41
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $225,000.00
  assertion result.relationship_reduction = $0.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CL04_SevereAbove_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_SevereAbove_Oracle:
  definition result.taxable_base equals $225,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.completed_age equals 41
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $225,000.00
  assertion result.relationship_reduction = $0.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8CL04_BelowFixed_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_BelowFixed_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $59,999.99
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $280,000.01
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_BelowIncrement_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_BelowIncrement_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $5,999.99
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $334,000.01
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_ExactFixed_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_ExactFixed_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $60,000.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $280,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_ExactIncrement_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_ExactIncrement_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $6,000.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $334,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_AboveFixed_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_AboveFixed_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $60,000.01
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $279,999.99
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CL04_AboveIncrement_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase
scope Test_W8CL04_AboveIncrement_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $6,000.01
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $333,999.99
  assertion result.reduced_taxable_base = $100,000.00
```
