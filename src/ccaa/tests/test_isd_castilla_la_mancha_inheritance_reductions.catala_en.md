> Using Isd_castilla_la_mancha_inheritance_reductions
> Using Fiscal_types

# W8-CM-02 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCM2Base0Below:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Base0Below:
  definition result.taxable_base equals -$0.01
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals false
  definition result.retention_met equals false
  definition result.operating_business equals false
  definition result.state_business_requirements_except_term equals false
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $17.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $17.00
  assertion result.disability_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCM2Base0Exact:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Base0Exact:
  definition result.taxable_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals false
  definition result.retention_met equals false
  definition result.operating_business equals false
  definition result.state_business_requirements_except_term equals false
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $17.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $17.00
  assertion result.disability_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCM2Base0Above:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Base0Above:
  definition result.taxable_base equals $0.01
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals false
  definition result.retention_met equals false
  definition result.operating_business equals false
  definition result.state_business_requirements_except_term equals false
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $17.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $17.01
  assertion result.disability_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCM2Base125000Below:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Base125000Below:
  definition result.taxable_base equals $124,999.99
  definition result.taxpayer_disability_level equals Between33And65
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals false
  definition result.retention_met equals false
  definition result.operating_business equals false
  definition result.state_business_requirements_except_term equals false
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $17.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $17.00
  assertion result.disability_reduction = $125,000.00
```

```catala
#[test]
declaration scope CoderCM2Base125000Exact:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Base125000Exact:
  definition result.taxable_base equals $125,000.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals false
  definition result.retention_met equals false
  definition result.operating_business equals false
  definition result.state_business_requirements_except_term equals false
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $17.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $17.00
  assertion result.disability_reduction = $125,000.00
```

```catala
#[test]
declaration scope CoderCM2Base125000Above:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Base125000Above:
  definition result.taxable_base equals $125,000.01
  definition result.taxpayer_disability_level equals Between33And65
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals false
  definition result.retention_met equals false
  definition result.operating_business equals false
  definition result.state_business_requirements_except_term equals false
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $17.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $17.01
  assertion result.disability_reduction = $125,000.00
```

```catala
#[test]
declaration scope CoderCM2Base225000Below:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Base225000Below:
  definition result.taxable_base equals $224,999.99
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals false
  definition result.retention_met equals false
  definition result.operating_business equals false
  definition result.state_business_requirements_except_term equals false
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $17.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $17.00
  assertion result.disability_reduction = $225,000.00
```

```catala
#[test]
declaration scope CoderCM2Base225000Exact:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Base225000Exact:
  definition result.taxable_base equals $225,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals false
  definition result.retention_met equals false
  definition result.operating_business equals false
  definition result.state_business_requirements_except_term equals false
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $17.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $17.00
  assertion result.disability_reduction = $225,000.00
```

```catala
#[test]
declaration scope CoderCM2Base225000Above:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Base225000Above:
  definition result.taxable_base equals $225,000.01
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.business_net_value equals $0.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals false
  definition result.retention_met equals false
  definition result.operating_business equals false
  definition result.state_business_requirements_except_term equals false
  definition result.cultural_reduction equals $0.00
  definition result.accumulated_previous_taxable_bases equals $17.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $17.01
  assertion result.disability_reduction = $225,000.00
```

```catala
#[test]
declaration scope CoderCM2OriginalValue:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2OriginalValue:
  definition result.taxable_base equals $1,150.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.additional_business_reduction = $40.00
  assertion result.reduced_taxable_base = $5.00
  assertion result.theoretical_taxable_base = $15.00
```

```catala
#[test]
declaration scope CoderCM2MissingRegional_Location_And_Domicile:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2MissingRegional_Location_And_Domicile:
  definition result.taxable_base equals $1,150.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals false
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.additional_business_reduction = $0.00
  assertion result.reduced_taxable_base = $45.00
  assertion result.theoretical_taxable_base = $55.00
```

```catala
#[test]
declaration scope CoderCM2MissingOperating_Business:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2MissingOperating_Business:
  definition result.taxable_base equals $1,150.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals false
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.additional_business_reduction = $0.00
  assertion result.reduced_taxable_base = $45.00
  assertion result.theoretical_taxable_base = $55.00
```

```catala
#[test]
declaration scope CoderCM2MissingState_Business_Requirements_Except_Term:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2MissingState_Business_Requirements_Except_Term:
  definition result.taxable_base equals $1,150.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals false
  definition result.cultural_reduction equals $5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.additional_business_reduction = $0.00
  assertion result.reduced_taxable_base = $45.00
  assertion result.theoretical_taxable_base = $55.00
```

```catala
#[test]
declaration scope CoderCM2MissingRetention_Met:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2MissingRetention_Met:
  definition result.taxable_base equals $1,150.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals false
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.additional_business_reduction = $0.00
  assertion result.reduced_taxable_base = $45.00
  assertion result.theoretical_taxable_base = $55.00
```

```catala
#[test]
declaration scope CoderCM2ZeroEquity:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2ZeroEquity:
  definition result.taxable_base equals $1,150.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $5.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.additional_business_reduction = $0.00
  assertion result.reduced_taxable_base = $45.00
  assertion result.theoretical_taxable_base = $55.00
```

```catala
#[test]
declaration scope CoderCM2NegativeEquity:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2NegativeEquity:
  definition result.taxable_base equals $1,150.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $2.00
  definition result.entity_net_equity equals -$1.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.additional_business_reduction = $0.00
  assertion result.reduced_taxable_base = $45.00
  assertion result.theoretical_taxable_base = $55.00
```

```catala
#[test]
declaration scope CoderCM2Debt:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Debt:
  definition result.taxable_base equals $1,150.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals -$1.00
  definition result.entity_net_equity equals $2.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.additional_business_reduction = $0.00
  assertion result.reduced_taxable_base = $45.00
  assertion result.theoretical_taxable_base = $55.00
```

```catala
#[test]
declaration scope CoderCM2Cap:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Cap:
  definition result.taxable_base equals $1,150.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $5.00
  definition result.entity_net_equity equals $2.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.additional_business_reduction = $40.00
  assertion result.reduced_taxable_base = $5.00
  assertion result.theoretical_taxable_base = $15.00
```

```catala
#[test]
declaration scope CoderCM2Ratio:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Ratio:
  definition result.taxable_base equals $1,150.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals true
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.additional_business_reduction = $13.33
  assertion result.reduced_taxable_base = $31.67
  assertion result.theoretical_taxable_base = $41.67
```

```catala
#[test]
declaration scope CoderCM2Listed:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Listed:
  definition result.taxable_base equals $1,150.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $1.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.additional_business_reduction = $0.00
  assertion result.reduced_taxable_base = $45.00
  assertion result.theoretical_taxable_base = $55.00
```

```catala
#[test]
declaration scope CoderCM2NegativeBenefit:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2NegativeBenefit:
  definition result.taxable_base equals $1,150.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals -$1.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals $5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.additional_business_reduction = $0.00
  assertion result.reduced_taxable_base = $45.00
  assertion result.theoretical_taxable_base = $55.00
```

```catala
#[test]
declaration scope CoderCM2Exhausted:
  output result scope Isd_castilla_la_mancha_inheritance_reductions.IsdCastillaLaManchaInheritanceReductions

scope CoderCM2Exhausted:
  definition result.taxable_base equals $2.00
  definition result.taxpayer_disability_level equals None
  definition result.relationship_reduction equals $50.00
  definition result.life_insurance_reduction equals $50.00
  definition result.habitual_home_reduction equals $40.00
  definition result.family_business_reduction equals $950.00
  definition result.other_compatible_reductions equals $10.00
  definition result.business_net_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.unlisted_shares equals false
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $0.00
  definition result.regional_location_and_domicile equals true
  definition result.retention_met equals true
  definition result.operating_business equals true
  definition result.state_business_requirements_except_term equals true
  definition result.cultural_reduction equals -$5.00
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```
