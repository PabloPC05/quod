> Using Isd_castilla_la_mancha_donation_reductions

# W8-CM-03 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCM3Base0Below:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3Base0Below:
  definition result.taxable_base_after_state_reductions equals -$0.01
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
```

```catala
#[test]
declaration scope CoderCM3Base0Exact:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3Base0Exact:
  definition result.taxable_base_after_state_reductions equals $0.00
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
```

```catala
#[test]
declaration scope CoderCM3Base0Above:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3Base0Above:
  definition result.taxable_base_after_state_reductions equals $0.01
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
```

```catala
#[test]
declaration scope CoderCM3OriginalValue:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3OriginalValue:
  definition result.taxable_base_after_state_reductions equals $50.00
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
declaration scope CoderCM3MissingRegional_Location_And_Domicile:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3MissingRegional_Location_And_Domicile:
  definition result.taxable_base_after_state_reductions equals $50.00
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
declaration scope CoderCM3MissingOperating_Business:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3MissingOperating_Business:
  definition result.taxable_base_after_state_reductions equals $50.00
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
declaration scope CoderCM3MissingState_Business_Requirements_Except_Term:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3MissingState_Business_Requirements_Except_Term:
  definition result.taxable_base_after_state_reductions equals $50.00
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
declaration scope CoderCM3MissingRetention_Met:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3MissingRetention_Met:
  definition result.taxable_base_after_state_reductions equals $50.00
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
declaration scope CoderCM3ZeroEquity:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3ZeroEquity:
  definition result.taxable_base_after_state_reductions equals $50.00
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
declaration scope CoderCM3NegativeEquity:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3NegativeEquity:
  definition result.taxable_base_after_state_reductions equals $50.00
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
declaration scope CoderCM3Debt:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3Debt:
  definition result.taxable_base_after_state_reductions equals $50.00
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
declaration scope CoderCM3Cap:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3Cap:
  definition result.taxable_base_after_state_reductions equals $50.00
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
declaration scope CoderCM3Ratio:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3Ratio:
  definition result.taxable_base_after_state_reductions equals $50.00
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
declaration scope CoderCM3Listed:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3Listed:
  definition result.taxable_base_after_state_reductions equals $50.00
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
declaration scope CoderCM3NegativeBenefit:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3NegativeBenefit:
  definition result.taxable_base_after_state_reductions equals $50.00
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
declaration scope CoderCM3Exhausted:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope CoderCM3Exhausted:
  definition result.taxable_base_after_state_reductions equals $2.00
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
