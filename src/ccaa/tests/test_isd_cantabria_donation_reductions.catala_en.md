> Using Isd_cantabria_donation_reductions

# W8-CB-03 · Pruebas del Coder

```catala
#[test]
declaration scope CB3_BaseNegative0_01:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_BaseNegative0_01:
  definition result.taxable_base equals -$0.01
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $0.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB3_Base0:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_Base0:
  definition result.taxable_base equals $0.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $0.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB3_Base0_01:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_Base0_01:
  definition result.taxable_base equals $0.01
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $0.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $10.01
```

```catala
#[test]
declaration scope CB3_Protected0:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_Protected0:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $99.00
  assertion result.historical_heritage_reduction = $95.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $199,806.00
  assertion result.theoretical_taxable_base = $199,816.00
```

```catala
#[test]
declaration scope CB3_Protected99999_99:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_Protected99999_99:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $99,999.99
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $99.00
  assertion result.historical_heritage_reduction = $95.00
  assertion result.protected_assets_reduction = $99,999.99
  assertion result.reduced_taxable_base = $99,806.01
  assertion result.theoretical_taxable_base = $99,816.01
```

```catala
#[test]
declaration scope CB3_Protected100000:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_Protected100000:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $100,000.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $99.00
  assertion result.historical_heritage_reduction = $95.00
  assertion result.protected_assets_reduction = $100,000.00
  assertion result.reduced_taxable_base = $99,806.00
  assertion result.theoretical_taxable_base = $99,816.00
```

```catala
#[test]
declaration scope CB3_Protected100000_01:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_Protected100000_01:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $100,000.01
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $99.00
  assertion result.historical_heritage_reduction = $95.00
  assertion result.protected_assets_reduction = $100,000.00
  assertion result.reduced_taxable_base = $99,806.00
  assertion result.theoretical_taxable_base = $99,816.00
```

```catala
#[test]
declaration scope CB3_MissingFormalities:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_MissingFormalities:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $100,000.00
  definition result.protected_assets_formalities_met equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $99.00
  assertion result.historical_heritage_reduction = $95.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $199,806.00
  assertion result.theoretical_taxable_base = $199,816.00
```

```catala
#[test]
declaration scope CB3_Age0:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_Age0:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 0
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,010.00
```

```catala
#[test]
declaration scope CB3_Age64:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_Age64:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,010.00
```

```catala
#[test]
declaration scope CB3_Age65:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_Age65:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $99.00
  assertion result.historical_heritage_reduction = $95.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $199,806.00
  assertion result.theoretical_taxable_base = $199,816.00
```

```catala
#[test]
declaration scope CB3_Age66:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_Age66:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $99.00
  assertion result.historical_heritage_reduction = $95.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $199,806.00
  assertion result.theoretical_taxable_base = $199,816.00
```

```catala
#[test]
declaration scope CB3_Disability:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_Disability:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $99.00
  assertion result.historical_heritage_reduction = $95.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $199,806.00
  assertion result.theoretical_taxable_base = $199,816.00
```

```catala
#[test]
declaration scope CB3_StrangerBusiness:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_StrangerBusiness:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals true
  definition result.unrelated_donee equals true
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $99.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $199,901.00
  assertion result.theoretical_taxable_base = $199,911.00
```

```catala
#[test]
declaration scope CB3_StrangerShares:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_StrangerShares:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals true
  definition result.unrelated_donee equals true
  definition result.is_shareholding equals true
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,010.00
```

```catala
#[test]
declaration scope CB3_StrangerFamily:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_StrangerFamily:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals true
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,010.00
```

```catala
#[test]
declaration scope CB3_FamilyShares:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_FamilyShares:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals true
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $99.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $199,901.00
  assertion result.theoretical_taxable_base = $199,911.00
```

```catala
#[test]
declaration scope CB3_Retention:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_Retention:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals false
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals false
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,010.00
```

```catala
#[test]
declaration scope CB3_ExactBalance:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_ExactBalance:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $0.26
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.05
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.family_business_reduction = $0.26
  assertion result.historical_heritage_reduction = $0.05
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $199,999.70
  assertion result.theoretical_taxable_base = $200,009.70
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_CB3_IncompatibleRelationship:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Reject_CB3_IncompatibleRelationship:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals true
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
```

```catala
#[test]
declaration scope CB3_OutsideThreeYears:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope CB3_OutsideThreeYears:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $100.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $99.00
  assertion result.historical_heritage_reduction = $95.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $199,806.00
  assertion result.theoretical_taxable_base = $199,806.00
```
