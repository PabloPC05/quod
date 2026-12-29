> Using Isd_murcia_inheritance_reductions
> Using Isd_state_tariff_and_tax

# W8-MU-02 · Oracle ciego · ISD 2026 · Región de Murcia · sucesiones · empresa, cesión y fincas

Fuentes fijadas en `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:745-813`.
Contrato de `isd_ccaa_tanda1.json` y ADR 082.

Se contrastan elecciones excluyentes de empresa y cultura, adjudicación de la finca y entrega cultural en los días hábiles 29, 30 y 31.

Los indicadores de conservación incluyen el plazo de cinco años y sus excepciones. El llamador acredita la ventana de cuatro años hasta la sucesión. La transmisión de la finca se acredita dentro o fuera del año.

## Empresa y participaciones

Sobre 1.000 €, el 99 % son 990 €. La vía familiar incluye el capital del miembro equiparado.

```catala
#[test]
declaration scope Test_W8MU02_SoleProprietor_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_SoleProprietor_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU02_OutsideRegion_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_OutsideRegion_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals false
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_FailedRetention_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_FailedRetention_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_Loss_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_Loss_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals true
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_FourthDegree_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_FourthDegree_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals true
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU02_Unrelated_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_Unrelated_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_GroupThree_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_GroupThree_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU02_CapitalZero_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_CapitalZero_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 0%
  definition result.family_participation equals 0%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_CapitalIndividualBelow_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_CapitalIndividualBelow_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 4.99%
  definition result.family_participation equals 4.99%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_CapitalIndividualExact_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_CapitalIndividualExact_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 5%
  definition result.family_participation equals 5%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU02_CapitalIndividualAbove_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_CapitalIndividualAbove_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 5.01%
  definition result.family_participation equals 5.01%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU02_CapitalFamilyBelow_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_CapitalFamilyBelow_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 1%
  definition result.family_participation equals 19.99%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_CapitalFamilyExact_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_CapitalFamilyExact_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 1%
  definition result.family_participation equals 20%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU02_CapitalFamilyAbove_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_CapitalFamilyAbove_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 1%
  definition result.family_participation equals 20.01%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU02_CapitalWhole_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_CapitalWhole_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 100%
  definition result.family_participation equals 100%
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU02_NotAwarded_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_NotAwarded_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals false
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_Waived_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_Waived_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_StateBenefit_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_StateBenefit_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals true
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

## Cesión cultural

Las fracciones de año sitúan la cesión a ambos lados del aniversario, con una diferencia aproximada de un día.

```catala
#[test]
declaration scope Test_W8MU02_TermZero_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_TermZero_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_TermBeforeFive_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_TermBeforeFive_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 4.99726
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_TermFive_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_TermFive_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 5.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_TermAfterFive_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_TermAfterFive_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 5.00274
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $500.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,500.00
  assertion result.theoretical_taxable_base = $9,500.00
```

```catala
#[test]
declaration scope Test_W8MU02_TermBeforeTen_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_TermBeforeTen_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 9.99726
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $500.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,500.00
  assertion result.theoretical_taxable_base = $9,500.00
```

```catala
#[test]
declaration scope Test_W8MU02_TermTen_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_TermTen_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $990.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU02_TermAfterTen_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_TermAfterTen_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.00274
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $990.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU02_Permanent_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_Permanent_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals true
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $1,000.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,000.00
  assertion result.theoretical_taxable_base = $9,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_LateDeed_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_LateDeed_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals false
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_IneligibleAssignment_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_IneligibleAssignment_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_NoOpinion_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_NoOpinion_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals false
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_DeliveryBefore_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_DeliveryBefore_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 29
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $990.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU02_DeliveryAfter_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_DeliveryAfter_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 31
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_StateCulture_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_StateCulture_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals true
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_ElectCulture_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_ElectCulture_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals true
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $990.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU02_ElectBusiness_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_ElectBusiness_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

## Finca rústica

```catala
#[test]
declaration scope Test_W8MU02_WholeParcel_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_WholeParcel_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $2,000.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $1,980.00
  assertion result.reduced_taxable_base = $8,020.00
  assertion result.theoretical_taxable_base = $8,020.00
```

```catala
#[test]
declaration scope Test_W8MU02_UnrelatedFarmer_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_UnrelatedFarmer_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $2,000.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_FourthDegreeFarmer_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_FourthDegreeFarmer_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals true
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $2,000.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $1,980.00
  assertion result.reduced_taxable_base = $8,020.00
  assertion result.theoretical_taxable_base = $8,020.00
```

```catala
#[test]
declaration scope Test_W8MU02_FarmNotFarmer_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_FarmNotFarmer_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $2,000.00
  definition result.professional_farmer_and_holding equals false
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_FarmNoAffection_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_FarmNoAffection_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $2,000.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals false
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_FarmNoRegistryNote_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_FarmNoRegistryNote_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $2,000.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals false
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_FarmLateTransfer_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_FarmLateTransfer_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $2,000.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals false
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU02_FarmNotAwarded_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_FarmNotAwarded_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $2,000.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals false
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

## Cierre individual

```catala
#[test]
declaration scope Test_W8MU02_BaseNegative_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_BaseNegative_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals -$0.01
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8MU02_BaseZero_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_BaseZero_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $0.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8MU02_BasePositive_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_BasePositive_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $0.01
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

10.000 − 990 − 1.980 − 100 = 6.930. El saldo anterior es 500.

```catala
#[test]
declaration scope Test_W8MU02_OtherAndPrior_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_OtherAndPrior_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $2,000.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals true
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $100.00
  definition result.accumulated_previous_taxable_bases equals $500.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $1,980.00
  assertion result.reduced_taxable_base = $6,930.00
  assertion result.theoretical_taxable_base = $7,430.00
```

```catala
#[test]
declaration scope Test_W8MU02_FloorBeforeAccumulation_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_FloorBeforeAccumulation_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals $11,000.00
  definition result.accumulated_previous_taxable_bases equals $500.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $500.00
```

```catala
#[test]
declaration scope Test_W8MU02_NegativeBenefit_Oracle:
  output result scope Isd_murcia_inheritance_reductions.IsdMurciaInheritanceReductions

scope Test_W8MU02_NegativeBenefit_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $0.00
  definition result.is_shareholding equals false
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.fourth_degree_collateral equals false
  definition result.regional_domiciles_met equals true
  definition result.business_retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.cultural_assets_value equals $0.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.rural_land_value equals $0.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.business_awarded equals true
  definition result.claims_business_reduction equals false
  definition result.claims_cultural_reduction equals false
  definition result.state_article_twenty_c_claimed equals false
  definition result.state_cultural_claimed equals false
  definition result.favourable_opinion_in_document equals true
  definition result.delivery_working_days equals 30
  definition result.land_awarded equals true
  definition result.transfer_within_year equals true
  definition result.other_compatible_reductions equals -$0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```
