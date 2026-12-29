> Using Isd_andalucia_inheritance_personal
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-AN-02 · Pruebas del Coder

Las fronteras de hechos ya acreditados se representan con los datos que
recibe el módulo según el ADR 083.

```catala
#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Zero:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Zero:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Cent:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Cent:
  definition result.habitual_home_value equals $0.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.01

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_LimitBelow:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_LimitBelow:
  definition result.habitual_home_value equals $122,606.46
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $121,380.40

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_LimitAt:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_LimitAt:
  definition result.habitual_home_value equals $122,606.47
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $121,380.41

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_LimitAbove:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_LimitAbove:
  definition result.habitual_home_value equals $122,606.48
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $121,380.42

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_CutBelow:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_CutBelow:
  definition result.habitual_home_value equals $123,844.91
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $122,606.46

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_CutAt:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_CutAt:
  definition result.habitual_home_value equals $123,844.92
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $122,606.47

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_CutAbove:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_CutAbove:
  definition result.habitual_home_value equals $123,844.93
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $122,606.47

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_CollateralAge0:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_CollateralAge0:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_CollateralAge64:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_CollateralAge64:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 64
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_CollateralAge65:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_CollateralAge65:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_CollateralAge66:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_CollateralAge66:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $9,900.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Cohabitation0:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Cohabitation0:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Garages0:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Garages0:
  definition result.habitual_home_value equals $1 * (10000.0 + 1000.0 * (decimal of (Integer.min of 0, 2)))
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $9,900.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Cohabitation1:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Cohabitation1:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Garages1:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Garages1:
  definition result.habitual_home_value equals $1 * (10000.0 + 1000.0 * (decimal of (Integer.min of 1, 2)))
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $10,890.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Cohabitation2:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Cohabitation2:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $9,900.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Garages2:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Garages2:
  definition result.habitual_home_value equals $1 * (10000.0 + 1000.0 * (decimal of (Integer.min of 2, 2)))
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $11,880.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Cohabitation3:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Cohabitation3:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $9,900.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Garages3:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Garages3:
  definition result.habitual_home_value equals $1 * (10000.0 + 1000.0 * (decimal of (Integer.min of 3, 2)))
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $11,880.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_OccupationMonth0:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_OccupationMonth0:
  definition result.habitual_home_value equals if 0 <= 12 then $10,000 else $0
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $9,900.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_OccupationMonth11:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_OccupationMonth11:
  definition result.habitual_home_value equals if 11 <= 12 then $10,000 else $0
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $9,900.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_OccupationMonth12:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_OccupationMonth12:
  definition result.habitual_home_value equals if 12 <= 12 then $10,000 else $0
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $9,900.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_OccupationMonth13:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_OccupationMonth13:
  definition result.habitual_home_value equals if 13 <= 12 then $10,000 else $0
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Retention0:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Retention0:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals 0 >= 3
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Retention2:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Retention2:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals 2 >= 3
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Retention3:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Retention3:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals 3 >= 3
  assertion result.habitual_home_reduction = $9,900.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Retention4:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Retention4:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals 4 >= 3
  assertion result.habitual_home_reduction = $9,900.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_DeathDuringRetention:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_DeathDuringRetention:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $9,900.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceHome_Unrelated:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Coder_InheritanceHome_Unrelated:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base0Below:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base0Below:
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base0At:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base0At:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base0Above:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base0Above:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base1000000Below:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base1000000Below:
  definition result.taxable_base equals $999,999.99
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base1000000At:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base1000000At:
  definition result.taxable_base equals $1,000,000.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base1000000Above:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base1000000Above:
  definition result.taxable_base equals $1,000,000.01
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base10000Below:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base10000Below:
  definition result.taxable_base equals $9,999.99
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $10,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base10000At:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base10000At:
  definition result.taxable_base equals $10,000.00
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $10,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base10000Above:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base10000Above:
  definition result.taxable_base equals $10,000.01
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $10,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base250000Below:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base250000Below:
  definition result.taxable_base equals $249,999.99
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals Between33And65
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $250,000.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base250000At:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base250000At:
  definition result.taxable_base equals $250,000.00
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals Between33And65
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $250,000.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base250000Above:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base250000Above:
  definition result.taxable_base equals $250,000.01
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals Between33And65
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $250,000.00
  assertion result.reduced_taxable_base = $0.01

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base500000Below:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base500000Below:
  definition result.taxable_base equals $499,999.99
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $500,000.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base500000At:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base500000At:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $500,000.00
  assertion result.reduced_taxable_base = $0.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Base500000Above:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Base500000Above:
  definition result.taxable_base equals $500,000.01
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $500,000.00
  assertion result.reduced_taxable_base = $0.01

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Child0:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Child0:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals if 0 < 21 then GroupI else GroupII
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000,000.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Child20:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Child20:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals if 20 < 21 then GroupI else GroupII
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000,000.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Child21:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Child21:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals if 21 < 21 then GroupI else GroupII
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000,000.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Child22:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Child22:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals if 22 < 21 then GroupI else GroupII
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000,000.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Disability0:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Disability0:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals if 0 >= 65 then AtLeast65 else if 0 >= 33 then Between33And65 else None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000,000.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Disability32:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Disability32:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals if 32 >= 65 then AtLeast65 else if 32 >= 33 then Between33And65 else None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000,000.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Disability33:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Disability33:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals if 33 >= 65 then AtLeast65 else if 33 >= 33 then Between33And65 else None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $250,000.00
  assertion result.reduced_taxable_base = $750,000.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Disability34:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Disability34:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals if 34 >= 65 then AtLeast65 else if 34 >= 33 then Between33And65 else None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $250,000.00
  assertion result.reduced_taxable_base = $750,000.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Disability64:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Disability64:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals if 64 >= 65 then AtLeast65 else if 64 >= 33 then Between33And65 else None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $250,000.00
  assertion result.reduced_taxable_base = $750,000.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Disability65:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Disability65:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals if 65 >= 65 then AtLeast65 else if 65 >= 33 then Between33And65 else None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $500,000.00
  assertion result.reduced_taxable_base = $500,000.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_Disability66:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_Disability66:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals if 66 >= 65 then AtLeast65 else if 66 >= 33 then Between33And65 else None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $500,000.00
  assertion result.reduced_taxable_base = $500,000.00

#[test]
declaration scope Test_W8AN02_Coder_InheritanceBase_CompatibleInsuranceAndBusiness:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Coder_InheritanceBase_CompatibleInsuranceAndBusiness:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.habitual_home_reduction equals $122,606.47
  definition result.life_insurance_reduction equals $9,000.00
  definition result.other_compatible_reductions equals $1,000.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $500,000.00
  assertion result.reduced_taxable_base = $367,393.53
```

## Rechazos del contrato

Ejecutar cada caso con `catala interpret --whole-program -s Reject_…`.
Cada llamada debe fallar por una aserción del módulo.

```catala
declaration scope Reject_W8AN02_Coder_InheritanceHome_NegativeValue:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Reject_W8AN02_Coder_InheritanceHome_NegativeValue:
  definition result.habitual_home_value equals -$0.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true

declaration scope Reject_W8AN02_Coder_InheritanceHome_IncompatibleKinship:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Reject_W8AN02_Coder_InheritanceHome_IncompatibleKinship:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true

declaration scope Reject_W8AN02_Coder_InheritanceBase_NegativeInsurance:
  output result scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Reject_W8AN02_Coder_InheritanceBase_NegativeInsurance:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.habitual_home_reduction equals $0.00
  definition result.life_insurance_reduction equals -$0.01
  definition result.other_compatible_reductions equals $0.00
```
