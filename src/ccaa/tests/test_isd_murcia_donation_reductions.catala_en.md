> Using Isd_murcia_donation_reductions
> Using Isd_state_tariff_and_tax

# W8-MU-04 · Pruebas del Coder

```catala
#[test]
declaration scope MU4_BaseNegative0_01:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_BaseNegative0_01:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $50.00
```

```catala
#[test]
declaration scope MU4_Base0:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Base0:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $50.00
```

```catala
#[test]
declaration scope MU4_Base0_01:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Base0_01:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $50.01
```

```catala
#[test]
declaration scope MU4_Business:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Business:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_FourthDegree:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_FourthDegree:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_Unrelated:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Unrelated:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Loss:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Loss:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Domiciles:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Domiciles:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Retention:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Retention:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_individual_participation0:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_individual_participation0:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_individual_participation4_99:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_individual_participation4_99:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_individual_participation5:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_individual_participation5:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_individual_participation5_01:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_individual_participation5_01:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_individual_participation100:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_individual_participation100:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_MU4_Excess_individual_participation:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Reject_MU4_Excess_individual_participation:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
```

```catala
#[test]
declaration scope MU4_family_participation0:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_family_participation0:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_family_participation19_99:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_family_participation19_99:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_family_participation20:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_family_participation20:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_family_participation20_01:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_family_participation20_01:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_family_participation100:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_family_participation100:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_MU4_Excess_family_participation:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Reject_MU4_Excess_family_participation:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
```

```catala
#[test]
declaration scope MU4_Years0_0:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Years0_0:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Years4_99726:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Years4_99726:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Years5_0:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Years5_0:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Years5_00274:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Years5_00274:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $50.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $950.00
  assertion result.theoretical_taxable_base = $1,000.00
```

```catala
#[test]
declaration scope MU4_Years9_99726:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Years9_99726:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $50.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $950.00
  assertion result.theoretical_taxable_base = $1,000.00
```

```catala
#[test]
declaration scope MU4_Years10_0:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Years10_0:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $99.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_Years10_00274:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Years10_00274:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $99.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_Permanent:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Permanent:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $100.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $900.00
  assertion result.theoretical_taxable_base = $950.00
```

```catala
#[test]
declaration scope MU4_LateDocument:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_LateDocument:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Revoked:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Revoked:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Farm:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Farm:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $99.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_FarmerAbsent:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_FarmerAbsent:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_LandRegistration:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_LandRegistration:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_LandRetention:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_LandRetention:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_FarmUnrelated:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_FarmUnrelated:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $99.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_FarmFourthDegree:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_FarmFourthDegree:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $99.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_ExactBalance:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_ExactBalance:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.26
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.26
  assertion result.reduced_taxable_base = $999.49
  assertion result.theoretical_taxable_base = $1,049.49
```

```catala
#[test]
declaration scope MU4_Age0:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Age0:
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
  definition result.donor_completed_age equals 0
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Age64:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Age64:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Age65:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Age65:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_Age66:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Age66:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_Disability:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Disability:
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
  definition result.donor_completed_age equals 60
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_Management0:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Management0:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals true
  definition result.retained_participation equals 0%
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_Management49_99:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Management49_99:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_Management50:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Management50:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Management50_01:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Management50_01:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Management100:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Management100:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals true
  definition result.retained_participation equals 100%
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_BoardOnly:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_BoardOnly:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $99.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $951.00
```

```catala
#[test]
declaration scope MU4_StateBusiness:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_StateBusiness:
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
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
```

```catala
#[test]
declaration scope MU4_Cash:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Cash:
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
  definition result.donor_completed_age equals 0
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $200.00
  definition result.adaptation_reduction equals $5.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $99.00
  assertion result.reduced_taxable_base = $696.00
  assertion result.theoretical_taxable_base = $746.00
```

```catala
#[test]
declaration scope MU4_Joint:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_Joint:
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
  definition result.donor_completed_age equals 0
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $200.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals true
  definition result.only_eligible_assets equals true
  definition result.aggregate_base_before_regional_reductions equals $1,500.00
  definition result.aggregate_regional_reductions equals $400.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $99.00
  assertion result.reduced_taxable_base = $701.00
  assertion result.theoretical_taxable_base = $1,100.00
```

```catala
#[test]
declaration scope MU4_JointFloor:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope MU4_JointFloor:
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
  definition result.donor_completed_age equals 0
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals true
  definition result.only_eligible_assets equals true
  definition result.aggregate_base_before_regional_reductions equals $1,000.00
  definition result.aggregate_regional_reductions equals $1,001.00
  definition result.accumulated_previous_taxable_bases equals $50.00
  assertion result.family_business_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.rural_land_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_MU4_Ineligible:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Reject_MU4_Ineligible:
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
  definition result.donor_completed_age equals 0
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals 0.0
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals true
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_MU4_Retained:
  output result scope Isd_murcia_donation_reductions.IsdMurciaDonationReductions

scope Reject_MU4_Retained:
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
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.continues_management equals false
  definition result.retained_participation equals -1%
  definition result.state_business_claimed equals false
  definition result.business_cash_reduction equals $0.00
  definition result.adaptation_reduction equals $0.00
  definition result.elects_joint_reductions equals false
  definition result.only_eligible_assets equals false
  definition result.aggregate_base_before_regional_reductions equals $0.00
  definition result.aggregate_regional_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50.00
```
