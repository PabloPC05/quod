> Using Isd_murcia_inheritance_reductions
> Using Isd_state_tariff_and_tax

# W8-MU-02 · Pruebas del Coder

```catala
#[test]
declaration scope MU2_BaseNegative0_01:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_BaseNegative0_01:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals -$0.01
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $50.00
```

```catala
#[test]
declaration scope MU2_Base0:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Base0:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $0.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $50.00
```

```catala
#[test]
declaration scope MU2_Base0_01:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Base0_01:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $0.01
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $50.01
```

```catala
#[test]
declaration scope MU2_Business:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Business:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_FourthDegree:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_FourthDegree:
  definition result.relationship_group equals GroupIV
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals true
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_Unrelated:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Unrelated:
  definition result.relationship_group equals GroupIV
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_Loss:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Loss:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals true
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_Domiciles:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Domiciles:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_Retention:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Retention:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_individual_participation0:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_individual_participation0:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 0%
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_individual_participation4_99:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_individual_participation4_99:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 4.99%
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_individual_participation5:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_individual_participation5:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 5%
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_individual_participation5_01:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_individual_participation5_01:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 5.01%
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_individual_participation100:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_individual_participation100:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 100%
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_MU2_Excess_individual_participation:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Reject_MU2_Excess_individual_participation:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 101%
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
```

```catala
#[test]
declaration scope MU2_family_participation0:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_family_participation0:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_family_participation19_99:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_family_participation19_99:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 19.99%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_family_participation20:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_family_participation20:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 20%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_family_participation20_01:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_family_participation20_01:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 20.01%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_family_participation100:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_family_participation100:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 100%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_MU2_Excess_family_participation:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Reject_MU2_Excess_family_participation:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 101%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
```

```catala
#[test]
declaration scope MU2_Years0_0:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Years0_0:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_Years4_99726:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Years4_99726:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 4.99726
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_Years5_0:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Years5_0:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 5.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_Years5_00274:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Years5_00274:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 5.00274
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $50.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $950.00
  assertion result.theoretical_taxable_base = $1,000.00
```

```catala
#[test]
declaration scope MU2_Years9_99726:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Years9_99726:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 9.99726
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $50.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $950.00
  assertion result.theoretical_taxable_base = $1,000.00
```

```catala
#[test]
declaration scope MU2_Years10_0:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Years10_0:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $99.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_Years10_00274:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Years10_00274:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.00274
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $99.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_Permanent:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Permanent:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals true
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $100.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $900.00
  assertion result.theoretical_taxable_base = $950.00
```

```catala
#[test]
declaration scope MU2_LateDocument:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_LateDocument:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_Revoked:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Revoked:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_Farm:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Farm:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $100.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $99.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_FarmerAbsent:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_FarmerAbsent:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $100.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_LandRegistration:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_LandRegistration:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $100.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_LandRetention:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_LandRetention:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $100.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals true
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_FarmUnrelated:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_FarmUnrelated:
  definition result.relationship_group equals GroupIV
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $100.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_FarmFourthDegree:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_FarmFourthDegree:
  definition result.relationship_group equals GroupIV
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals true
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $100.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $99.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_ExactBalance:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_ExactBalance:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.26
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.26
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.26
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.26
  assertion result.reduced_taxable_base = $999.49
  assertion result.theoretical_taxable_base = $1,049.49
```

```catala
#[test]
declaration scope MU2_Delivery0:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Delivery0:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $99.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_Delivery29:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Delivery29:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 29
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $99.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_Delivery30:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Delivery30:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $99.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU2_Delivery31:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Delivery31:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 31
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_Opinion:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Opinion:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_NotAwarded:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_NotAwarded:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_TransferOutsideYear:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_TransferOutsideYear:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $100.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals true
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_LandNotAwarded:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_LandNotAwarded:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $100.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU2_Compatible:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_Compatible:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $100.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $950.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $99.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $50.00
```

```catala
#[test]
declaration scope MU2_NegativeRelief:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope MU2_NegativeRelief:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals -$10.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_MU2_Both:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Reject_MU2_Both:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_MU2_StateBusiness:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Reject_MU2_StateBusiness:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $100.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals true
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 0
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_MU2_StateCulture:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Reject_MU2_StateCulture:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $1,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $100.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals false
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals true
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
```
