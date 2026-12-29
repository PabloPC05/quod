> Using Isd_murcia_donation_reductions
> Using Isd_state_tariff_and_tax

# W8-MU-04 · Oracle ciego · ISD 2026 · Región de Murcia · donaciones · bienes y acumulación

Fuentes fijadas en `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:857-897`, `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:947-961`, `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:971-979`.
Contrato de `isd_ccaa_tanda1.json` y ADR 082.

Se separan la edad del donante, la dirección efectiva y los porcentajes de capital. La opción de acumulación modifica únicamente la base teórica.

Los indicadores de conservación incluyen el plazo de cinco años y sus excepciones. El llamador acredita la ventana de tres años entre las mismas personas.

## Empresa y participaciones

Sobre 1.000 €, el 99 % son 990 €. La vía familiar incluye el capital del miembro equiparado.

```catala
#[test]
declaration scope Test_W8MU04_SoleProprietor_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_SoleProprietor_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_OutsideRegion_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_OutsideRegion_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_FailedRetention_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_FailedRetention_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_Loss_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_Loss_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_FourthDegree_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_FourthDegree_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_Unrelated_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_Unrelated_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_GroupThree_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_GroupThree_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_CapitalZero_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_CapitalZero_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_CapitalIndividualBelow_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_CapitalIndividualBelow_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_CapitalIndividualExact_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_CapitalIndividualExact_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_CapitalIndividualAbove_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_CapitalIndividualAbove_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_CapitalFamilyBelow_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_CapitalFamilyBelow_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_CapitalFamilyExact_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_CapitalFamilyExact_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_CapitalFamilyAbove_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_CapitalFamilyAbove_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_CapitalWhole_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_CapitalWhole_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_BelowAge_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_BelowAge_Oracle:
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
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_AboveAge_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_AboveAge_Oracle:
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
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_DisabledDonor_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_DisabledDonor_Oracle:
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
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_ManagementBelow_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_ManagementBelow_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 75%
  definition result.family_participation equals 75%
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals true
  definition result.retained_participation equals 49.99%
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_ManagementHalf_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_ManagementHalf_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 75%
  definition result.family_participation equals 75%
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals true
  definition result.retained_participation equals 50%
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_ManagementAbove_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_ManagementAbove_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 75%
  definition result.family_participation equals 75%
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals true
  definition result.retained_participation equals 50.01%
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_ManagementBoardOnly_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_ManagementBoardOnly_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxable_base_after_state_reductions equals $10,000.00
  definition result.exempt_business_value equals $1,000.00
  definition result.is_shareholding equals true
  definition result.individual_participation equals 75%
  definition result.family_participation equals 75%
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 50%
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_StateBenefit_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_StateBenefit_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals true
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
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
declaration scope Test_W8MU04_TermZero_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_TermZero_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_TermBeforeFive_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_TermBeforeFive_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_TermFive_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_TermFive_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_TermAfterFive_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_TermAfterFive_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $500.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,500.00
  assertion result.theoretical_taxable_base = $9,500.00
```

```catala
#[test]
declaration scope Test_W8MU04_TermBeforeTen_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_TermBeforeTen_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $500.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,500.00
  assertion result.theoretical_taxable_base = $9,500.00
```

```catala
#[test]
declaration scope Test_W8MU04_TermTen_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_TermTen_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $990.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_TermAfterTen_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_TermAfterTen_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $990.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,010.00
  assertion result.theoretical_taxable_base = $9,010.00
```

```catala
#[test]
declaration scope Test_W8MU04_Permanent_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_Permanent_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $1,000.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $9,000.00
  assertion result.theoretical_taxable_base = $9,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_LateDeed_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_LateDeed_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_IneligibleAssignment_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_IneligibleAssignment_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

## Finca rústica

```catala
#[test]
declaration scope Test_W8MU04_WholeParcel_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_WholeParcel_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $1,980.00
  assertion result.reduced_taxable_base = $8,020.00
  assertion result.theoretical_taxable_base = $8,020.00
```

```catala
#[test]
declaration scope Test_W8MU04_UnrelatedFarmer_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_UnrelatedFarmer_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $1,980.00
  assertion result.reduced_taxable_base = $8,020.00
  assertion result.theoretical_taxable_base = $8,020.00
```

```catala
#[test]
declaration scope Test_W8MU04_FarmNotFarmer_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_FarmNotFarmer_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_FarmNoAffection_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_FarmNoAffection_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_W8MU04_FarmNoRegistryNote_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_FarmNoRegistryNote_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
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
declaration scope Test_W8MU04_BaseNegative_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_BaseNegative_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8MU04_BaseZero_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_BaseZero_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8MU04_BasePositive_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_BasePositive_Oracle:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

10.000 − 990 − 500 − 1.980 − 300 − 90 = 6.140. Se acumulan 1.000.

```catala
#[test]
declaration scope Test_W8MU04_IndependentBenefits_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_IndependentBenefits_Oracle:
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
  definition result.cultural_assets_value equals $1,000.00
  definition result.public_document_in_time equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 6.0
  definition result.rural_land_value equals $2,000.00
  definition result.professional_farmer_and_holding equals true
  definition result.farm_retention_met equals true
  definition result.land_registration_met equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $300.00
  definition result.adaptation_reduction equals $90.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $1,000.00
  assertion result.family_business_reduction = $990.00
  assertion result.cultural_reduction = $500.00
  assertion result.rural_land_reduction = $1,980.00
  assertion result.reduced_taxable_base = $6,140.00
  assertion result.theoretical_taxable_base = $7,140.00
```

La entrega previa de 3.930 no se redujo. Restan 6.070 de tope, que al 99 % reducen 6.009,30 de los 10.000 actuales.

```catala
#[test]
declaration scope Test_W8MU04_OrdinaryAccumulation_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_OrdinaryAccumulation_Oracle:
  definition result.relationship_group equals GroupIII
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $6,009.30
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals true
  definition result.aggregate_base_before_regional_reductions equals $13,930.00
  definition result.aggregate_regional_reductions equals $9,900.00
  definition result.accumulated_previous_taxable_bases equals $3,930.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $3,990.70
  assertion result.theoretical_taxable_base = $7,920.70
```

El bloque de 13.930 comparte el tope de 10.000 y solo permite restar 9.900 una vez.

```catala
#[test]
declaration scope Test_W8MU04_JointOption_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_JointOption_Oracle:
  definition result.relationship_group equals GroupIII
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $6,009.30
  definition result.elects_joint_reductions equals true
  definition result.only_eligible_assets equals true
  definition result.aggregate_base_before_regional_reductions equals $13,930.00
  definition result.aggregate_regional_reductions equals $9,900.00
  definition result.accumulated_previous_taxable_bases equals $3,930.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $3,990.70
  assertion result.theoretical_taxable_base = $4,030.00
```

```catala
#[test]
declaration scope Test_W8MU04_JointFloor_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_JointFloor_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxable_base_after_state_reductions equals $90.00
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $99.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals true
  definition result.only_eligible_assets equals true
  definition result.aggregate_base_before_regional_reductions equals $190.00
  definition result.aggregate_regional_reductions equals $198.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8MU04_NegativeBenefit_Oracle:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Test_W8MU04_NegativeBenefit_Oracle:
  definition result.relationship_group equals GroupIII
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals -$0.01
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
```
