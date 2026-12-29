> Using Isd_la_rioja_donation_assets

# W8-LR-05 · ISD 2026 · La Rioja · Donaciones · empresa, participaciones y fincas

Desde los 60 años para empresa y 65 para participaciones se admite también la alternativa de incapacidad. La remuneración directiva supera estrictamente el 50 % y la mejora cultural alcanza ambas modalidades.

## Empresa · El expediente acredita vínculo, domicilio y permanencia de cinco años

```catala
#[test]
declaration scope Test_W8LR05_BusinessOrdinary_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessOrdinary_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessCultural_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessCultural_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $99.50
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessNoExemption_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessNoExemption_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals false
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessExcludedRelative_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessExcludedRelative_Oracle:
  definition result.business_relative_eligible equals false
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessMoved_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessMoved_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals false
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessImpaired_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessImpaired_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals false
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessSoldYearFour_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessSoldYearFour_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals false
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $200.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessRetainedYearSix_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessRetainedYearSix_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $200.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $198.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessZero_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessZero_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $0.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessCent_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessCent_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $0.01
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessAge59_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessAge59_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 59
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessAge61_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessAge61_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 61
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessIncapacity_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessIncapacity_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 59
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessLostExemption_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessLostExemption_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessStillDirector_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessStillDirector_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals false
  definition result.cultural_business equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals true
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_BusinessStillActive_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationBusiness
scope Test_W8LR05_BusinessStillActive_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 60
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.donor_ceased_activity equals false
  assertion result.family_business_reduction = $0.00
```

## Participaciones · 1.000 × (700 − 200) / 800 da 625 € afectos antes del porcentaje

```catala
#[test]
declaration scope Test_W8LR05_SharesIndividualAt_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesIndividualAt_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR05_SharesIndividualBelow_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesIndividualBelow_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesIndividualAbove_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesIndividualAbove_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR05_SharesFamilyBelow_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesFamilyBelow_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.1999
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesFamilyAdoptiveSecond_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesFamilyAdoptiveSecond_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.2
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR05_SharesFamilyAdoptiveThirdExcluded_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesFamilyAdoptiveThirdExcluded_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.04
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesFamilyAffinityThird_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesFamilyAffinityThird_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.03
  definition result.family_share equals 0.2
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR05_SharesFamilyAffinityFourthExcluded_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesFamilyAffinityFourthExcluded_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.03
  definition result.family_share equals 0.03
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesFamilyBloodFourth_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesFamilyBloodFourth_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.02
  definition result.family_share equals 0.2
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR05_SharesFamilyBloodFifthExcluded_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesFamilyBloodFifthExcluded_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.02
  definition result.family_share equals 0.02
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesFamilyAbove_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesFamilyAbove_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.2001
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR05_SharesNoShares_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesNoShares_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $0.00
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.other_wealth_exemption_requirements equals false
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesNoNetAssets_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesNoNetAssets_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $200.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesAllNecessary_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesAllNecessary_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $1,000.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $990.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesNoExemption_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesNoExemption_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals false
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesMoved_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesMoved_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals false
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesImpaired_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesImpaired_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals false
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesExcludedRelative_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesExcludedRelative_Oracle:
  definition result.business_relative_eligible equals false
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesNoIntermediateRounding_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesNoIntermediateRounding_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $0.05
  definition result.necessary_assets equals $2.00
  definition result.activity_debts equals $1.00
  definition result.net_equity equals $2.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.02
```

```catala
#[test]
declaration scope Test_W8LR05_SharesExactFraction_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesExactFraction_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1.00
  definition result.necessary_assets equals $1.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $3.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.33
```

```catala
#[test]
declaration scope Test_W8LR05_SharesAge64_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesAge64_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesAge66_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesAge66_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR05_SharesIncapacity_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesIncapacity_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR05_SharesLostExemption_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesLostExemption_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesStillDirector_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesStillDirector_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals false
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesCultural_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesCultural_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $621.88
```

```catala
#[test]
declaration scope Test_W8LR05_SharesCulturalSingleRounding_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesCulturalSingleRounding_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals true
  definition result.share_value equals $0.05
  definition result.necessary_assets equals $2.00
  definition result.activity_debts equals $1.00
  definition result.net_equity equals $2.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5001
  assertion result.share_reduction = $0.02
```

```catala
#[test]
declaration scope Test_W8LR05_SharesBelowHalf_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesBelowHalf_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.4999
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_SharesHalf_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationShares
scope Test_W8LR05_SharesHalf_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_exemption equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.cultural_business equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.management_income_share equals 0.5
  assertion result.share_reduction = $0.00
```

## Explotación o finca · Incorporación hasta el ejercicio siguiente y fuerza mayor acreditada

```catala
#[test]
declaration scope Test_W8LR05_FarmNextYear_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationFarm
scope Test_W8LR05_FarmNextYear_Oracle:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.donor_professional_farmer equals true
  assertion result.farm_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8LR05_FarmIneligibleRelative_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationFarm
scope Test_W8LR05_FarmIneligibleRelative_Oracle:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals false
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.donor_professional_farmer equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_FarmLateHolder_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationFarm
scope Test_W8LR05_FarmLateHolder_Oracle:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals false
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.donor_professional_farmer equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_FarmEarlySale_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationFarm
scope Test_W8LR05_FarmEarlySale_Oracle:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals false
  definition result.documented_force_majeure equals false
  definition result.donor_professional_farmer equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_FarmForceMajeure_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationFarm
scope Test_W8LR05_FarmForceMajeure_Oracle:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals false
  definition result.documented_force_majeure equals true
  definition result.donor_professional_farmer equals true
  assertion result.farm_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8LR05_FarmMissingTransferorStatus_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationFarm
scope Test_W8LR05_FarmMissingTransferorStatus_Oracle:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.donor_professional_farmer equals false
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR05_FarmOneEuro_Oracle:
  output result scope Isd_la_rioja_donation_assets.IsdLaRiojaDonationFarm
scope Test_W8LR05_FarmOneEuro_Oracle:
  definition result.farm_value equals $1.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.donor_professional_farmer equals true
  assertion result.farm_reduction = $0.99
  assertion result.farm_reduction - $1.00 = -$0.01
```
