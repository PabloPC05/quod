> Using Isd_castilla_la_mancha_donation_reductions

# W8-CM-03 · Oracle · 16

```catala
#[test]
declaration scope Test_Isd_CM03_Shares_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_Shares_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $19,700.00
  assertion result.theoretical_taxable_base = $19,800.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_Business_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_Business_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $19,600.00
  assertion result.theoretical_taxable_base = $19,700.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_AssetsAboveEquity_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_AssetsAboveEquity_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $19,600.00
  assertion result.theoretical_taxable_base = $19,700.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_AssetsBelowZero_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_AssetsBelowZero_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_OneThird_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_OneThird_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $19,866.67
  assertion result.theoretical_taxable_base = $19,966.67
```

```catala
#[test]
declaration scope Test_Isd_CM03_EquityBelowZero_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_EquityBelowZero_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_EquityAtZero_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_EquityAtZero_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_EquityAboveZero_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_EquityAboveZero_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $19,600.00
  assertion result.theoretical_taxable_base = $19,700.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_Missing_unlisted_shares_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_Missing_unlisted_shares_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_Missing_regional_location_and_domicile_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_Missing_regional_location_and_domicile_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_Missing_retention_met_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_Missing_retention_met_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_Missing_operating_business_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_Missing_operating_business_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_Missing_state_business_requirements_except_term_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_Missing_state_business_requirements_except_term_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $20,000.00
  assertion result.theoretical_taxable_base = $20,100.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_Cultural_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_Cultural_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $19,500.00
  assertion result.theoretical_taxable_base = $19,600.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_Exhausted_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_Exhausted_Oracle:
  definition result.taxable_base_after_state_reductions equals $100.00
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
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_NegativeBenefit_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_NegativeBenefit_Oracle:
  definition result.taxable_base_after_state_reductions equals $20,000.00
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
  assertion result.reduced_taxable_base = $19,700.00
  assertion result.theoretical_taxable_base = $19,800.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_BaseBelowZero_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_BaseBelowZero_Oracle:
  definition result.taxable_base_after_state_reductions equals -$0.01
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
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_BaseAtZero_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_BaseAtZero_Oracle:
  definition result.taxable_base_after_state_reductions equals $0.00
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
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM03_BaseAboveZero_Oracle:
  output result scope Isd_castilla_la_mancha_donation_reductions.IsdCastillaLaManchaDonationReductions

scope Test_Isd_CM03_BaseAboveZero_Oracle:
  definition result.taxable_base_after_state_reductions equals $0.01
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
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $100.01
```
