> Using Isd_castilla_la_mancha_inheritance_reductions
> Using Fiscal_types

# W8-CM-02 · Oracle · 14, 15

```catala
#[test]
declaration scope Test_Isd_CM02_Shares_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Shares_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $300.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $19,700.00
  assertion result.theoretical_taxable_base = $19,800.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_Business_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Business_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $400.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $19,600.00
  assertion result.theoretical_taxable_base = $19,700.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_AssetsAboveEquity_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_AssetsAboveEquity_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $11,000.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $400.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $19,600.00
  assertion result.theoretical_taxable_base = $19,700.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_AssetsBelowZero_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_AssetsBelowZero_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals -$0.01
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_OneThird_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_OneThird_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $133.33
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $19,866.67
  assertion result.theoretical_taxable_base = $19,966.67
```

```catala
#[test]
declaration scope Test_Isd_CM02_EquityBelowZero_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_EquityBelowZero_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals -$0.01
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_EquityAtZero_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_EquityAtZero_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_EquityAboveZero_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_EquityAboveZero_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $0.01
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $400.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $19,600.00
  assertion result.theoretical_taxable_base = $19,700.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_Missing_unlisted_shares_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Missing_unlisted_shares_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_Missing_regional_location_and_domicile_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Missing_regional_location_and_domicile_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals false
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_Missing_retention_met_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Missing_retention_met_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals false
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_Missing_operating_business_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Missing_operating_business_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals false
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_Missing_state_business_requirements_except_term_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Missing_state_business_requirements_except_term_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals false
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_Cultural_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Cultural_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $200.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $300.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $19,500.00
  assertion result.theoretical_taxable_base = $19,600.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_Exhausted_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Exhausted_Oracle:
  definition result.taxable_base equals $100.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $300.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_NegativeBenefit_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_NegativeBenefit_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals -$0.01
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $300.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $19,700.00
  assertion result.theoretical_taxable_base = $19,800.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_BaseBelowZero_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_BaseBelowZero_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_BaseAtZero_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_BaseAtZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_BaseAboveZero_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_BaseAboveZero_Oracle:
  definition result.taxable_base equals $0.01
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $100.01
```

```catala
#[test]
declaration scope Test_Isd_CM02_Compatible_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Compatible_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.relationship_reduction equals $1,000.00
  definition result.life_insurance_reduction equals $200.00
  definition result.habitual_home_reduction equals $300.00
  definition result.family_business_reduction equals $7,125.00
  definition result.other_compatible_reductions equals $125.00
  definition result.business_net_value equals $10,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $2,000.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $300.00
  assertion result.disability_reduction = $125,000.00
  assertion result.reduced_taxable_base = $63,950.00
  assertion result.theoretical_taxable_base = $64,050.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_Below125000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Below125000_Oracle:
  definition result.taxable_base equals $124,999.99
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $125,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_At125000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_At125000_Oracle:
  definition result.taxable_base equals $125,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $125,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_Above125000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Above125000_Oracle:
  definition result.taxable_base equals $125,000.01
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $125,000.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $100.01
```

```catala
#[test]
declaration scope Test_Isd_CM02_Below225000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Below225000_Oracle:
  definition result.taxable_base equals $224,999.99
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $225,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_At225000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_At225000_Oracle:
  definition result.taxable_base equals $225,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $225,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM02_Above225000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope Test_Isd_CM02_Above225000_Oracle:
  definition result.taxable_base equals $225,000.01
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $7,500.00
  definition result.entity_net_equity equals $10,000.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $100.00
  assertion result.additional_business_reduction = $0.00
  assertion result.disability_reduction = $225,000.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $100.01
```
