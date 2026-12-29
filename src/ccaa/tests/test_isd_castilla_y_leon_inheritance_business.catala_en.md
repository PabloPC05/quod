> Using Isd_castilla_y_leon_inheritance_business

# W8-CL-03 · Pruebas del Coder · ISD 2026 · Castilla y León · Sucesiones · explotaciones, empresas y participaciones

```catala
#[test]
declaration scope Test_W8CL03_Coder_Degree0:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_Degree0:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_Degree2:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_Degree2:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 2
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_Degree3:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_Degree3:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_Degree4:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_Degree4:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_Direct:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_Direct:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_FarmSold:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_FarmSold:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals false
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_FarmImpaired:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_FarmImpaired:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals false
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_NonProfessional:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_NonProfessional:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals false
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_NonLocal:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_NonLocal:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals false
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_NoFarm:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_NoFarm:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $0.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_CentFarm:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_CentFarm:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $0.01
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true
  assertion result.farm_reduction = $0.01

#[test]
declaration scope Test_W8CL03_Coder_Earned0:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_Earned0:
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
  definition result.qualifying_income_share equals 0.0
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_Earned1:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_Earned1:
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

#[test]
declaration scope Test_W8CL03_Coder_Earned2:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_Earned2:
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

#[test]
declaration scope Test_W8CL03_Coder_Earned3:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_Earned3:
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

#[test]
declaration scope Test_W8CL03_Coder_Expropriation:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_Expropriation:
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

#[test]
declaration scope Test_W8CL03_Coder_Successor:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_Successor:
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

#[test]
declaration scope Test_W8CL03_Coder_Sold:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_Sold:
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

#[test]
declaration scope Test_W8CL03_Coder_Inactive:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_Inactive:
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

#[test]
declaration scope Test_W8CL03_Coder_Impaired:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_Impaired:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals false
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals true
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_Passive0:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Passive0:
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

#[test]
declaration scope Test_W8CL03_Coder_Passive1:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Passive1:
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

#[test]
declaration scope Test_W8CL03_Coder_Passive2:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Passive2:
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

#[test]
declaration scope Test_W8CL03_Coder_Passive3:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Passive3:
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

#[test]
declaration scope Test_W8CL03_Coder_Capital0:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Capital0:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_Capital1:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Capital1:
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

#[test]
declaration scope Test_W8CL03_Coder_Capital2:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Capital2:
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

#[test]
declaration scope Test_W8CL03_Coder_Capital3:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Capital3:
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

#[test]
declaration scope Test_W8CL03_Coder_Family0:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Family0:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.01
  definition result.family_share equals 0.0
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_Family1:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Family1:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.01
  definition result.family_share equals 0.1999
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_Family2:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Family2:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.01
  definition result.family_share equals 0.2
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_Family3:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Family3:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.01
  definition result.family_share equals 0.2001
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_Income0:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Income0:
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
  definition result.management_income_share equals 0.0
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_Income1:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Income1:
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

#[test]
declaration scope Test_W8CL03_Coder_Income2:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Income2:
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

#[test]
declaration scope Test_W8CL03_Coder_Income3:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Income3:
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

#[test]
declaration scope Test_W8CL03_Coder_Missing_unlisted:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Missing_unlisted:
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

#[test]
declaration scope Test_W8CL03_Coder_Missing_both_domiciles_local:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Missing_both_domiciles_local:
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

#[test]
declaration scope Test_W8CL03_Coder_Missing_effective_management:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Missing_effective_management:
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

#[test]
declaration scope Test_W8CL03_Coder_Missing_tax_domicile_kept:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Missing_tax_domicile_kept:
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

#[test]
declaration scope Test_W8CL03_Coder_Missing_no_substantial_loss:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Missing_no_substantial_loss:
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

#[test]
declaration scope Test_W8CL03_Coder_Missing_retained_five_years_or_death:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_Missing_retained_five_years_or_death:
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

#[test]
declaration scope Test_W8CL03_Coder_SharesSuccessor:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_SharesSuccessor:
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

#[test]
declaration scope Test_W8CL03_Coder_SharesExpropriation:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_SharesExpropriation:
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

#[test]
declaration scope Test_W8CL03_Coder_FarmYears0:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_FarmYears0:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals |2026-03-31| >= (Date.add_round_down of |2026-03-31|, 5 year)
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_FarmYears1:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_FarmYears1:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals |2031-03-30| >= (Date.add_round_down of |2026-03-31|, 5 year)
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_FarmYears2:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_FarmYears2:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals |2031-03-31| >= (Date.add_round_down of |2026-03-31|, 5 year)
  assertion result.farm_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_FarmYears3:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Test_W8CL03_Coder_FarmYears3:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals $100.00
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals |2031-04-01| >= (Date.add_round_down of |2026-03-31|, 5 year)
  assertion result.farm_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_SuccessorYears0:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_SuccessorYears0:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals false
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals |2026-03-31| >= (Date.add_round_down of |2026-03-31|, 7 year)
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_SuccessorYears1:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_SuccessorYears1:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals false
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals |2033-03-30| >= (Date.add_round_down of |2026-03-31|, 7 year)
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_SuccessorYears2:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_SuccessorYears2:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals false
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals |2033-03-31| >= (Date.add_round_down of |2026-03-31|, 7 year)
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_SuccessorYears3:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonBusiness

scope Test_W8CL03_Coder_SuccessorYears3:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals false
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals |2033-04-01| >= (Date.add_round_down of |2026-03-31|, 7 year)
  definition result.net_business_value equals $100.00
  definition result.local_business equals true
  definition result.personal_direct_activity equals true
  definition result.qualifying_income_share equals 0.5
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_CapitalDegree0:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_CapitalDegree0:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.01
  definition result.family_share equals if 0 >= 2 and 0 <= 4 then 20% else 1%
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_CapitalDegree1:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_CapitalDegree1:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.01
  definition result.family_share equals if 3 >= 2 and 3 <= 4 then 20% else 1%
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_CapitalDegree2:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_CapitalDegree2:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.01
  definition result.family_share equals if 4 >= 2 and 4 <= 4 then 20% else 1%
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_CapitalDegree3:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_CapitalDegree3:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 0.01
  definition result.family_share equals if 5 >= 2 and 5 <= 4 then 20% else 1%
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_PassiveDividend0:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_PassiveDividend0:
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
  definition result.passive_days equals if 0% >= 90% then 90 else 91
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_PassiveDividend1:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_PassiveDividend1:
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
  definition result.passive_days equals if 89.99% >= 90% then 90 else 91
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8CL03_Coder_PassiveDividend2:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_PassiveDividend2:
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
  definition result.passive_days equals if 90% >= 90% then 90 else 91
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_PassiveDividend3:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_PassiveDividend3:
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
  definition result.passive_days equals if 90.01% >= 90% then 90 else 91
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_PassiveProfitYear0:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_PassiveProfitYear0:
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
  definition result.passive_days equals if 0 <= 10 then 90 else 91
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_PassiveProfitYear1:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_PassiveProfitYear1:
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
  definition result.passive_days equals if 9 <= 10 then 90 else 91
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_PassiveProfitYear2:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_PassiveProfitYear2:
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
  definition result.passive_days equals if 10 <= 10 then 90 else 91
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $99.00

#[test]
declaration scope Test_W8CL03_Coder_PassiveProfitYear3:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Test_W8CL03_Coder_PassiveProfitYear3:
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
  definition result.passive_days equals if 11 <= 10 then 90 else 91
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
  assertion result.share_reduction = $0.00
```

## Entradas que deben fallar por aserción · ADR 083 §2

Ejecutar cada ámbito `Reject_` por separado con `catala interpret --whole-program -s`.

```catala
declaration scope Reject_W8CL03_Coder_NegativeFarm:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonFarm

scope Reject_W8CL03_Coder_NegativeFarm:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.no_substantial_loss equals true
  definition result.farm_value equals -$0.01
  definition result.local_farm equals true
  definition result.deceased_professional_farmer equals true
  definition result.retention_met equals true

declaration scope Reject_W8CL03_Coder_InvalidShare:
  output result scope Isd_castilla_y_leon_inheritance_business.IsdCastillaYLeonShares

scope Reject_W8CL03_Coder_InvalidShare:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.no_substantial_loss equals true
  definition result.retained_five_years_or_death equals true
  definition result.expropriated equals false
  definition result.qualifying_successor_keeps_seven_years equals false
  definition result.individual_share equals 1.01
  definition result.family_share equals 0.1
  definition result.share_value equals $100.00
  definition result.unlisted equals true
  definition result.both_domiciles_local equals true
  definition result.passive_days equals 90
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.tax_domicile_kept equals true
```
