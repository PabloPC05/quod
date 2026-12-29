> Using Isd_castilla_y_leon_inheritance_base
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CL-04 · Pruebas del Coder · ISD 2026 · Castilla y León · Sucesiones · reducciones personales y complemento

```catala
#[test]
declaration scope Test_W8CL04_Coder_Age0:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Age0:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals None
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

#[test]
declaration scope Test_W8CL04_Coder_Age20:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Age20:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals None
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

#[test]
declaration scope Test_W8CL04_Coder_Age21:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Age21:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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

#[test]
declaration scope Test_W8CL04_Coder_Age22:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Age22:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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

#[test]
declaration scope Test_W8CL04_Coder_AllComponents:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_AllComponents:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals Between33And65
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $3,000.00
  definition result.remaining_state_reductions equals $1,000.00
  definition result.cultural_reduction equals $2,000.00
  definition result.compensation_reduction equals $500.00
  definition result.victim_reduction equals $1,500.00
  definition result.selected_farm_or_business_reduction equals $20,000.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $125,000.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $187,000.00
  assertion result.reduced_taxable_base = $100,000.00

#[test]
declaration scope Test_W8CL04_Coder_AboveFloor:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_AboveFloor:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $200,000.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $225,000.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $15,000.00

#[test]
declaration scope Test_W8CL04_Coder_StateKinship:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_StateKinship:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals Between33And65
  definition result.completed_age equals 21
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
  assertion result.reduced_taxable_base = $367,006.54

#[test]
declaration scope Test_W8CL04_Coder_Signed0:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Signed0:
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 21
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

#[test]
declaration scope Test_W8CL04_Coder_Signed1:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Signed1:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 21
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

#[test]
declaration scope Test_W8CL04_Coder_Signed2:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Signed2:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 21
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

#[test]
declaration scope Test_W8CL04_Coder_Disability125000_0:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Disability125000_0:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals Between33And65
  definition result.completed_age equals 21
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

#[test]
declaration scope Test_W8CL04_Coder_Disability125000_1:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Disability125000_1:
  definition result.taxable_base equals $124,999.99
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals Between33And65
  definition result.completed_age equals 21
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

#[test]
declaration scope Test_W8CL04_Coder_Disability125000_2:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Disability125000_2:
  definition result.taxable_base equals $125,000.00
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals Between33And65
  definition result.completed_age equals 21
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

#[test]
declaration scope Test_W8CL04_Coder_Disability125000_3:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Disability125000_3:
  definition result.taxable_base equals $125,000.01
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals Between33And65
  definition result.completed_age equals 21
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

#[test]
declaration scope Test_W8CL04_Coder_Disability225000_0:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Disability225000_0:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.completed_age equals 21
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

#[test]
declaration scope Test_W8CL04_Coder_Disability225000_1:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Disability225000_1:
  definition result.taxable_base equals $224,999.99
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.completed_age equals 21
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

#[test]
declaration scope Test_W8CL04_Coder_Disability225000_2:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Disability225000_2:
  definition result.taxable_base equals $225,000.00
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.completed_age equals 21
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

#[test]
declaration scope Test_W8CL04_Coder_Disability225000_3:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Disability225000_3:
  definition result.taxable_base equals $225,000.01
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.completed_age equals 21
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

#[test]
declaration scope Test_W8CL04_Coder_Fixed0:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Fixed0:
  definition result.taxable_base equals $340,000.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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

#[test]
declaration scope Test_W8CL04_Coder_ExhaustedVariable0:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_ExhaustedVariable0:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8CL04_Coder_Fixed1:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Fixed1:
  definition result.taxable_base equals $399,999.99
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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

#[test]
declaration scope Test_W8CL04_Coder_ExhaustedVariable1:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_ExhaustedVariable1:
  definition result.taxable_base equals $59,999.99
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8CL04_Coder_Fixed2:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Fixed2:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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

#[test]
declaration scope Test_W8CL04_Coder_ExhaustedVariable2:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_ExhaustedVariable2:
  definition result.taxable_base equals $60,000.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8CL04_Coder_Fixed3:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Fixed3:
  definition result.taxable_base equals $400,000.01
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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

#[test]
declaration scope Test_W8CL04_Coder_ExhaustedVariable3:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_ExhaustedVariable3:
  definition result.taxable_base equals $60,000.01
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8CL04_Coder_AgeIncrement0:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_AgeIncrement0:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 20
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $340,000.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $66,000.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8CL04_Coder_AgeIncrement1:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_AgeIncrement1:
  definition result.taxable_base equals $405,999.99
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 20
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $340,000.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $66,000.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8CL04_Coder_AgeIncrement2:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_AgeIncrement2:
  definition result.taxable_base equals $406,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 20
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $340,000.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $66,000.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8CL04_Coder_AgeIncrement3:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_AgeIncrement3:
  definition result.taxable_base equals $406,000.01
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 20
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $340,000.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $66,000.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01

#[test]
declaration scope Test_W8CL04_Coder_Floor0:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Floor0:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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

#[test]
declaration scope Test_W8CL04_Coder_Floor1:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Floor1:
  definition result.taxable_base equals $399,999.99
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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

#[test]
declaration scope Test_W8CL04_Coder_Floor2:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Floor2:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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

#[test]
declaration scope Test_W8CL04_Coder_Floor3:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Floor3:
  definition result.taxable_base equals $400,000.01
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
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

#[test]
declaration scope Test_W8CL04_Coder_Prior0:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Prior0:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 20
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $328,000.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $66,000.00
  assertion result.variable_reduction = $6,000.00
  assertion result.reduced_taxable_base = $100,000.00

#[test]
declaration scope Test_W8CL04_Coder_Prior1:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Prior1:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 20
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $5,999.99
  definition result.remaining_state_reductions equals $328,000.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $66,000.00
  assertion result.variable_reduction = $0.01
  assertion result.reduced_taxable_base = $100,000.00

#[test]
declaration scope Test_W8CL04_Coder_Prior2:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Prior2:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 20
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $6,000.00
  definition result.remaining_state_reductions equals $328,000.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $66,000.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $100,000.00

#[test]
declaration scope Test_W8CL04_Coder_Prior3:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Test_W8CL04_Coder_Prior3:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 20
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $6,000.01
  definition result.remaining_state_reductions equals $328,000.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true
  assertion result.disability_reduction = $0.00
  assertion result.relationship_reduction = $66,000.00
  assertion result.variable_reduction = $0.00
  assertion result.reduced_taxable_base = $99,999.99
```

## Entradas que deben fallar por aserción · ADR 083 §2

Ejecutar cada ámbito `Reject_` por separado con `catala interpret --whole-program -s`.

```catala
declaration scope Reject_W8CL04_Coder_InvalidMinor:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Reject_W8CL04_Coder_InvalidMinor:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals true

declaration scope Reject_W8CL04_Coder_Incompatible:
  output result scope Isd_castilla_y_leon_inheritance_base.IsdCastillaYLeonInheritanceBase

scope Reject_W8CL04_Coder_Incompatible:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.completed_age equals 21
  definition result.state_relationship_reduction equals $15,956.87
  definition result.life_insurance_reduction equals $0.00
  definition result.remaining_state_reductions equals $0.00
  definition result.cultural_reduction equals $0.00
  definition result.compensation_reduction equals $0.00
  definition result.victim_reduction equals $0.00
  definition result.selected_farm_or_business_reduction equals $0.00
  definition result.selection_valid equals false
```
