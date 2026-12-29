> Using Isd_cantabria_donation_reductions

# W8-CB-03 · Oracle ciego · ISD 2026 · Cantabria · donaciones · mejoras y patrimonio protegido

Fuentes fijadas en `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:641-659`.
Contrato de `isd_ccaa_tanda1.json` y ADR 082.

El 99 % para extraños sin adquirentes familiares se contrasta con participaciones excluidas. La aportación protegida se limita sobre el exceso sujeto al ISD.

El plazo de tres años ya se ha aplicado al sumar bases anteriores. La permanencia de cinco años se acredita por separado para empresa y patrimonio histórico.

## Donante y adquirente

La empresa de 10.000 aporta 9.900 y el patrimonio histórico de 20.000 aporta 19.000. Con ambos beneficios quedan 171.100.

```catala
#[test]
declaration scope Test_W8CB03_DonorAge64_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_DonorAge64_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $20,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,000.00
```

```catala
#[test]
declaration scope Test_W8CB03_DonorAge65_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_DonorAge65_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $20,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $9,900.00
  assertion result.historical_heritage_reduction = $19,000.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $171,100.00
  assertion result.theoretical_taxable_base = $171,100.00
```

```catala
#[test]
declaration scope Test_W8CB03_DonorAge66_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_DonorAge66_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $20,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $9,900.00
  assertion result.historical_heritage_reduction = $19,000.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $171,100.00
  assertion result.theoretical_taxable_base = $171,100.00
```

```catala
#[test]
declaration scope Test_W8CB03_PermanentDisability_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_PermanentDisability_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.exempt_business_value equals $10,000.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $20,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $9,900.00
  assertion result.historical_heritage_reduction = $19,000.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $171,100.00
  assertion result.theoretical_taxable_base = $171,100.00
```

```catala
#[test]
declaration scope Test_W8CB03_NoBusinessRetention_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_NoBusinessRetention_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals false
  definition result.historical_heritage_value equals $20,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $19,000.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $181,000.00
  assertion result.theoretical_taxable_base = $181,000.00
```

```catala
#[test]
declaration scope Test_W8CB03_NoHeritageRetention_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_NoHeritageRetention_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $20,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals false
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $9,900.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $190,100.00
  assertion result.theoretical_taxable_base = $190,100.00
```

```catala
#[test]
declaration scope Test_W8CB03_FourthDegreeShares_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_FourthDegreeShares_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals true
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $20,000.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $9,900.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $190,100.00
  assertion result.theoretical_taxable_base = $190,100.00
```

```catala
#[test]
declaration scope Test_W8CB03_UnrelatedBusiness_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_UnrelatedBusiness_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals true
  definition result.unrelated_donee equals true
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $9,900.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $190,100.00
  assertion result.theoretical_taxable_base = $190,100.00
```

```catala
#[test]
declaration scope Test_W8CB03_UnrelatedShares_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_UnrelatedShares_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals true
  definition result.unrelated_donee equals true
  definition result.is_shareholding equals true
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,000.00
```

```catala
#[test]
declaration scope Test_W8CB03_FamilyPresent_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_FamilyPresent_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals true
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,000.00
```

## Aportación sujeta y cierre

```catala
#[test]
declaration scope Test_W8CB03_ProtectedZero_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_ProtectedZero_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $0.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,000.00
```

```catala
#[test]
declaration scope Test_W8CB03_ProtectedBelow_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_ProtectedBelow_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $0.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $99,999.99
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $99,999.99
  assertion result.reduced_taxable_base = $100,000.01
  assertion result.theoretical_taxable_base = $100,000.01
```

```catala
#[test]
declaration scope Test_W8CB03_ProtectedAt_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_ProtectedAt_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $0.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $100,000.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $100,000.00
  assertion result.reduced_taxable_base = $100,000.00
  assertion result.theoretical_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CB03_ProtectedAbove_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_ProtectedAbove_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $0.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $100,000.01
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $100,000.00
  assertion result.reduced_taxable_base = $100,000.00
  assertion result.theoretical_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8CB03_NoFormalities_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_NoFormalities_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $0.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $100,000.00
  definition result.protected_assets_formalities_met equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,000.00
```

```catala
#[test]
declaration scope Test_W8CB03_Combined_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_Combined_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.relative_through_fourth_degree equals true
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $20,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $110,000.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $5,000.00
  assertion result.family_business_reduction = $9,900.00
  assertion result.historical_heritage_reduction = $19,000.00
  assertion result.protected_assets_reduction = $100,000.00
  assertion result.reduced_taxable_base = $71,100.00
  assertion result.theoretical_taxable_base = $76,100.00
```

```catala
#[test]
declaration scope Test_W8CB03_BaseNegative_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_BaseNegative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $0.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB03_BaseZero_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_BaseZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $0.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB03_BaseCent_Oracle:
  output result scope Isd_cantabria_donation_reductions.IsdCantabriaDonationReductions

scope Test_W8CB03_BaseCent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.exempt_business_value equals $0.00
  definition result.relative_through_fourth_degree equals false
  definition result.no_family_acquirers equals false
  definition result.unrelated_donee equals false
  definition result.is_shareholding equals false
  definition result.business_retention_met equals true
  definition result.historical_heritage_value equals $0.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.heritage_retention_met equals true
  definition result.protected_contribution_subject_to_isd equals $0.00
  definition result.protected_assets_formalities_met equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.protected_assets_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```
