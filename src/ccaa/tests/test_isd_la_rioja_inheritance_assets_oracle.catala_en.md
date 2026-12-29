> Using Isd_la_rioja_inheritance_assets

# W8-LR-02 · ISD 2026 · La Rioja · Sucesiones · reducciones propias

El 99,5 % cultural corresponde a empresa o negocio, mientras que las participaciones no cotizadas se reducen al 99 % del valor afecto. El límite de 122.606,47 € se aplica al resultado del 95 % por vivienda.

## Empresa · El expediente acredita vínculo, domicilio y permanencia de cinco años

```catala
#[test]
declaration scope Test_W8LR02_BusinessOrdinary_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness
scope Test_W8LR02_BusinessOrdinary_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8LR02_BusinessCultural_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness
scope Test_W8LR02_BusinessCultural_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals true
  assertion result.family_business_reduction = $99.50
```

```catala
#[test]
declaration scope Test_W8LR02_BusinessNoExemption_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness
scope Test_W8LR02_BusinessNoExemption_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals false
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_BusinessExcludedRelative_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness
scope Test_W8LR02_BusinessExcludedRelative_Oracle:
  definition result.business_relative_eligible equals false
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_BusinessMoved_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness
scope Test_W8LR02_BusinessMoved_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals false
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_BusinessImpaired_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness
scope Test_W8LR02_BusinessImpaired_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_BusinessSoldYearFour_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness
scope Test_W8LR02_BusinessSoldYearFour_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals false
  definition result.net_business_value equals $200.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_BusinessRetainedYearSix_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness
scope Test_W8LR02_BusinessRetainedYearSix_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $200.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $198.00
```

```catala
#[test]
declaration scope Test_W8LR02_BusinessZero_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness
scope Test_W8LR02_BusinessZero_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $0.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_BusinessCent_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness
scope Test_W8LR02_BusinessCent_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $0.01
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.01
```

## Participaciones · 1.000 × (700 − 200) / 800 da 625 € afectos antes del porcentaje

```catala
#[test]
declaration scope Test_W8LR02_SharesIndividualAt_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesIndividualAt_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR02_SharesIndividualBelow_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesIndividualBelow_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_SharesIndividualAbove_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesIndividualAbove_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR02_SharesFamilyBelow_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesFamilyBelow_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.1999
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_SharesFamilyAdoptiveSecond_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesFamilyAdoptiveSecond_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.2
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR02_SharesFamilyAdoptiveThirdExcluded_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesFamilyAdoptiveThirdExcluded_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.04
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_SharesFamilyAffinityThird_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesFamilyAffinityThird_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.03
  definition result.family_share equals 0.2
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR02_SharesFamilyAffinityFourthExcluded_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesFamilyAffinityFourthExcluded_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.03
  definition result.family_share equals 0.03
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_SharesFamilyBloodFourth_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesFamilyBloodFourth_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.02
  definition result.family_share equals 0.2
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR02_SharesFamilyBloodFifthExcluded_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesFamilyBloodFifthExcluded_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.02
  definition result.family_share equals 0.02
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_SharesFamilyAbove_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesFamilyAbove_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.2001
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $618.75
```

```catala
#[test]
declaration scope Test_W8LR02_SharesNoShares_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesNoShares_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $0.00
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.other_wealth_exemption_requirements equals false
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_SharesNoNetAssets_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesNoNetAssets_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $200.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_SharesAllNecessary_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesAllNecessary_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $1,000.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $990.00
```

```catala
#[test]
declaration scope Test_W8LR02_SharesNoExemption_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesNoExemption_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals false
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_SharesMoved_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesMoved_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals false
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_SharesImpaired_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesImpaired_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals false
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_SharesExcludedRelative_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesExcludedRelative_Oracle:
  definition result.business_relative_eligible equals false
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_SharesNoIntermediateRounding_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesNoIntermediateRounding_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $0.05
  definition result.necessary_assets equals $2.00
  definition result.activity_debts equals $1.00
  definition result.net_equity equals $2.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.02
```

```catala
#[test]
declaration scope Test_W8LR02_SharesExactFraction_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesExactFraction_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1.00
  definition result.necessary_assets equals $1.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $3.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.33
```

```catala
#[test]
declaration scope Test_W8LR02_SharesListed_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares
scope Test_W8LR02_SharesListed_Oracle:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $700.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $800.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals false
  assertion result.share_reduction = $0.00
```

## Explotación o finca · Incorporación hasta el ejercicio siguiente y fuerza mayor acreditada

```catala
#[test]
declaration scope Test_W8LR02_FarmNextYear_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm
scope Test_W8LR02_FarmNextYear_Oracle:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8LR02_FarmIneligibleRelative_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm
scope Test_W8LR02_FarmIneligibleRelative_Oracle:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals false
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_FarmLateHolder_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm
scope Test_W8LR02_FarmLateHolder_Oracle:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals false
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_FarmEarlySale_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm
scope Test_W8LR02_FarmEarlySale_Oracle:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals false
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_FarmForceMajeure_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm
scope Test_W8LR02_FarmForceMajeure_Oracle:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals false
  definition result.documented_force_majeure equals true
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8LR02_FarmMissingTransferorStatus_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm
scope Test_W8LR02_FarmMissingTransferorStatus_Oracle:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals false
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_FarmOneEuro_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm
scope Test_W8LR02_FarmOneEuro_Oracle:
  definition result.farm_value equals $1.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $0.99
  assertion result.farm_reduction - $1.00 = -$0.01
```

## Vivienda habitual acreditada según el artículo 58 · Mayor de 65 años y dos años previos para colaterales

```catala
#[test]
declaration scope Test_W8LR02_HomeDirect_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeDirect_Oracle:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 20
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $95.00
```

```catala
#[test]
declaration scope Test_W8LR02_HomeUnrelated_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeUnrelated_Oracle:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_HomeAge64_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeAge64_Oracle:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 64
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_HomeAge65_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeAge65_Oracle:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_HomeAge66_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeAge66_Oracle:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $95.00
```

```catala
#[test]
declaration scope Test_W8LR02_HomeOneYear_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeOneYear_Oracle:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_HomeThreeYears_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeThreeYears_Oracle:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $95.00
```

```catala
#[test]
declaration scope Test_W8LR02_HomeEarlySale_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeEarlySale_Oracle:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals false
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_HomeZero_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeZero_Oracle:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8LR02_HomeCent_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeCent_Oracle:
  definition result.habitual_home_value equals $0.01
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8LR02_HomeBelowCap_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeBelowCap_Oracle:
  definition result.habitual_home_value equals $122,606.46
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $116,476.14
```

```catala
#[test]
declaration scope Test_W8LR02_HomeAtCap_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeAtCap_Oracle:
  definition result.habitual_home_value equals $122,606.47
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $116,476.15
```

```catala
#[test]
declaration scope Test_W8LR02_HomeAboveCap_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeAboveCap_Oracle:
  definition result.habitual_home_value equals $122,606.48
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $116,476.16
```

```catala
#[test]
declaration scope Test_W8LR02_HomeBelowCrossover_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeBelowCrossover_Oracle:
  definition result.habitual_home_value equals $129,059.43
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $122,606.46
```

```catala
#[test]
declaration scope Test_W8LR02_HomeAtCrossover_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeAtCrossover_Oracle:
  definition result.habitual_home_value equals $129,059.44
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope Test_W8LR02_HomeAboveCrossover_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeAboveCrossover_Oracle:
  definition result.habitual_home_value equals $129,059.45
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope Test_W8LR02_HomeLarge_Oracle:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome
scope Test_W8LR02_HomeLarge_Oracle:
  definition result.habitual_home_value equals $200,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $122,606.47
```
