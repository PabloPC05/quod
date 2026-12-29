> Using Isd_castilla_y_leon_inheritance_business

# W8-CL-03 · ISD 2026 · Castilla y León · Sucesiones · explotaciones, empresas y participaciones

El 99 % se calcula sobre cada activo admisible. El expediente aporta los plazos, el capital familiar hasta cuarto grado y los días pasivos tras depurar dividendos y beneficios retenidos. El parentesco del heredero se comprueba por separado.

## Artículo 16 · Explotación o usufructo, incluidos colaterales consanguíneos hasta tercero

```catala
#[test]
declaration scope Test_W8CL03_Zero_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_Zero_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $0.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_Cent_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_Cent_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $0.01
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8CL03_Usufruct_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_Usufruct_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $1.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.99
  assertion result.farm_reduction - $1.00 = -$0.01
```

```catala
#[test]
declaration scope Test_W8CL03_Farm_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_Farm_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_Collateral2_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_Collateral2_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 2
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_Collateral3_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_Collateral3_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_Collateral4_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_Collateral4_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_Collateral5_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_Collateral5_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 5
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_FarmAffinity_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_FarmAffinity_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_FarmImpaired_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_FarmImpaired_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals false
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_FarmNonLocal_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_FarmNonLocal_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals false
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_FarmNonFarmer_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_FarmNonFarmer_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals false
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_FarmSoldEarly_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm
scope Test_W8CL03_FarmSoldEarly_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals false
  assertion result.farm_reduction = $0.00
```

## Artículo 17.1 · Actividad personal del causante o del cónyuge adjudicatario

```catala
#[test]
declaration scope Test_W8CL03_BusinessDirect_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessDirect_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_BusinessThird_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessThird_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_BusinessFourth_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessFourth_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_BusinessAffinity_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessAffinity_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 2
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_BusinessImpaired_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessImpaired_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals false
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_BusinessSoldYearFour_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessSoldYearFour_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals false
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_BusinessExpropriation_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessExpropriation_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals false
  definition result.expropriated equals true
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_BusinessSuccessorSevenYears_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessSuccessorSevenYears_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals false
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals true
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_BusinessIncomeBelow_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessIncomeBelow_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.4999
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_BusinessIncomeAbove_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessIncomeAbove_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5001
  assertion result.family_business_reduction = $99.00
```

## Artículo 17.2 · Participaciones y dirección efectiva

```catala
#[test]
declaration scope Test_W8CL03_SharesDirect_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesDirect_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesThird_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesThird_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesFourth_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesFourth_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesAffinity_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesAffinity_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 2
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesImpaired_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesImpaired_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals false
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesSoldYearFour_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesSoldYearFour_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals false
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesExpropriation_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesExpropriation_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals false
  definition result.expropriated equals true
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesSuccessorSevenYears_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesSuccessorSevenYears_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals false
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesIncomeBelow_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesIncomeBelow_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.4999
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesIncomeAbove_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesIncomeAbove_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5001
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_BusinessOutside_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessOutside_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $100.00
  definition result.local_business equals false
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_BusinessIndirect_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessIndirect_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals false
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_BusinessSpouse_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness
scope Test_W8CL03_BusinessSpouse_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $123.45
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $122.22
```

```catala
#[test]
declaration scope Test_W8CL03_SharesIndividualBelow_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesIndividualBelow_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesIndividualAbove_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesIndividualAbove_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesFamilyFourthDegree_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesFamilyFourthDegree_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.2
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesFamilyFifthExcluded_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesFamilyFifthExcluded_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.04
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesFamilyBelow_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesFamilyBelow_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.1999
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesFamilyAbove_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesFamilyAbove_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.2001
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesListed_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesListed_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals false
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesDomicileOutside_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesDomicileOutside_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals false
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesPassiveZero_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesPassiveZero_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 0
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesPassive89_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesPassive89_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 89
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesPassive91_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesPassive91_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 91
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesNoManagement_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesNoManagement_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals false
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL03_SharesMoved_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares
scope Test_W8CL03_SharesMoved_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals false
  assertion result.share_reduction = $0.00
```
