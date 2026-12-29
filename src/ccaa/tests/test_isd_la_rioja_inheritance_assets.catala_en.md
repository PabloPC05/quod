> Using Isd_la_rioja_inheritance_assets

# W8-LR-02 · Pruebas del Coder · ISD 2026 · La Rioja · Sucesiones · reducciones propias

```catala
#[test]
declaration scope Test_W8LR02_Coder_Ordinary:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_Ordinary:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8LR02_Coder_Cultural:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_Cultural:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals true
  assertion result.family_business_reduction = $99.50

#[test]
declaration scope Test_W8LR02_Coder_Missing_business_relative_eligible:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_Missing_business_relative_eligible:
  definition result.business_relative_eligible equals false
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Missing_local_domiciles_kept:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_Missing_local_domiciles_kept:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals false
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Missing_retention_without_impairment:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_Missing_retention_without_impairment:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals false
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Missing_wealth_tax_exemption:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_Missing_wealth_tax_exemption:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals false
  definition result.cultural_business equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_ZeroBusiness:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_ZeroBusiness:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $0.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_CentBusiness:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_CentBusiness:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $0.01
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.01

#[test]
declaration scope Test_W8LR02_Coder_Capital0:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_Capital0:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Capital1:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_Capital1:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Capital2:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_Capital2:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $49.50

#[test]
declaration scope Test_W8LR02_Coder_Capital3:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_Capital3:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $49.50

#[test]
declaration scope Test_W8LR02_Coder_Family0:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_Family0:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Family1:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_Family1:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.1999
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Family2:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_Family2:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.2
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $49.50

#[test]
declaration scope Test_W8LR02_Coder_Family3:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_Family3:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.2001
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $49.50

#[test]
declaration scope Test_W8LR02_Coder_NoShares:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_NoShares:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $0.00
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_AllDebt:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_AllDebt:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $25.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_FullyAffected:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_FullyAffected:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $50.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $99.00

#[test]
declaration scope Test_W8LR02_Coder_FractionalCent:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_FractionalCent:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $0.01
  definition result.necessary_assets equals $2.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $3.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.01

#[test]
declaration scope Test_W8LR02_Coder_SingleRounding:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_SingleRounding:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $0.50
  definition result.necessary_assets equals $1.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $3.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.17

#[test]
declaration scope Test_W8LR02_Coder_SharesMissing_business_relative_eligible:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_SharesMissing_business_relative_eligible:
  definition result.business_relative_eligible equals false
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_SharesMissing_local_domiciles_kept:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_SharesMissing_local_domiciles_kept:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals false
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_SharesMissing_retention_without_impairment:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_SharesMissing_retention_without_impairment:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals false
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_SharesMissing_other_wealth_exemption_requirements:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_SharesMissing_other_wealth_exemption_requirements:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals false
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_SharesMissing_unlisted:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_SharesMissing_unlisted:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals false
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Farm:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm

scope Test_W8LR02_Coder_Farm:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $99.00

#[test]
declaration scope Test_W8LR02_Coder_ForceMajeure:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm

scope Test_W8LR02_Coder_ForceMajeure:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals false
  definition result.documented_force_majeure equals true
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $99.00

#[test]
declaration scope Test_W8LR02_Coder_Disposal:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm

scope Test_W8LR02_Coder_Disposal:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals false
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_LateIncorporation:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm

scope Test_W8LR02_Coder_LateIncorporation:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals false
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_NonRelative:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm

scope Test_W8LR02_Coder_NonRelative:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals false
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_NonFarmer:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm

scope Test_W8LR02_Coder_NonFarmer:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals true
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals false
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Collateral0:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_Collateral0:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Collateral64:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_Collateral64:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 64
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Collateral65:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_Collateral65:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Collateral66:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_Collateral66:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $95.00

#[test]
declaration scope Test_W8LR02_Coder_Cohabitation0:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_Cohabitation0:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Cohabitation1:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_Cohabitation1:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_Cohabitation2:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_Cohabitation2:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $95.00

#[test]
declaration scope Test_W8LR02_Coder_Cohabitation3:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_Cohabitation3:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $95.00

#[test]
declaration scope Test_W8LR02_Coder_Direct:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_Direct:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 18
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $95.00

#[test]
declaration scope Test_W8LR02_Coder_SoldHome:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_SoldHome:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals false
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_HomeLimit0:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeLimit0:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_HomeLimit1:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeLimit1:
  definition result.habitual_home_value equals $122,606.46
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $116,476.14

#[test]
declaration scope Test_W8LR02_Coder_HomeLimit2:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeLimit2:
  definition result.habitual_home_value equals $122,606.47
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $116,476.15

#[test]
declaration scope Test_W8LR02_Coder_HomeLimit3:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeLimit3:
  definition result.habitual_home_value equals $122,606.48
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $116,476.16

#[test]
declaration scope Test_W8LR02_Coder_HomeLimit4:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeLimit4:
  definition result.habitual_home_value equals $129,059.43
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $122,606.46

#[test]
declaration scope Test_W8LR02_Coder_HomeLimit5:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeLimit5:
  definition result.habitual_home_value equals $129,059.44
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $122,606.47

#[test]
declaration scope Test_W8LR02_Coder_HomeLimit6:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeLimit6:
  definition result.habitual_home_value equals $129,059.45
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $122,606.47

#[test]
declaration scope Test_W8LR02_Coder_FarmYears0:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm

scope Test_W8LR02_Coder_FarmYears0:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals |2026-03-31| >= (Date.add_round_down of |2026-03-31|, 5 year)
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_FarmYears1:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm

scope Test_W8LR02_Coder_FarmYears1:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals |2031-03-30| >= (Date.add_round_down of |2026-03-31|, 5 year)
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_FarmYears2:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm

scope Test_W8LR02_Coder_FarmYears2:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals |2031-03-31| >= (Date.add_round_down of |2026-03-31|, 5 year)
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $99.00

#[test]
declaration scope Test_W8LR02_Coder_FarmYears3:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceFarm

scope Test_W8LR02_Coder_FarmYears3:
  definition result.farm_value equals $100.00
  definition result.eligible_farm_relative equals true
  definition result.professional_holder_by_next_year equals true
  definition result.retention_met equals |2031-04-01| >= (Date.add_round_down of |2026-03-31|, 5 year)
  definition result.documented_force_majeure equals false
  definition result.deceased_farmer_lessor_or_assignor equals true
  assertion result.farm_reduction = $99.00

#[test]
declaration scope Test_W8LR02_Coder_BloodDegree0:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_BloodDegree0:
  definition result.business_relative_eligible equals 0 >= 2 and 0 <= 4
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_BloodDegree1:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_BloodDegree1:
  definition result.business_relative_eligible equals 3 >= 2 and 3 <= 4
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8LR02_Coder_BloodDegree2:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_BloodDegree2:
  definition result.business_relative_eligible equals 4 >= 2 and 4 <= 4
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8LR02_Coder_BloodDegree3:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_BloodDegree3:
  definition result.business_relative_eligible equals 5 >= 2 and 5 <= 4
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_AffinityDegree0:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_AffinityDegree0:
  definition result.business_relative_eligible equals 0 >= 2 and 0 <= 3
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_AffinityDegree1:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_AffinityDegree1:
  definition result.business_relative_eligible equals 2 >= 2 and 2 <= 3
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8LR02_Coder_AffinityDegree2:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_AffinityDegree2:
  definition result.business_relative_eligible equals 3 >= 2 and 3 <= 3
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8LR02_Coder_AffinityDegree3:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Test_W8LR02_Coder_AffinityDegree3:
  definition result.business_relative_eligible equals 4 >= 2 and 4 <= 3
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals $100.00
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_AdoptiveCapital0:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_AdoptiveCapital0:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals if 0 >= 2 and 0 <= 2 then 20% else 0%
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_AdoptiveCapital1:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_AdoptiveCapital1:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals if 1 >= 2 and 1 <= 2 then 20% else 0%
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_AdoptiveCapital2:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_AdoptiveCapital2:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals if 2 >= 2 and 2 <= 2 then 20% else 0%
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $49.50

#[test]
declaration scope Test_W8LR02_Coder_AdoptiveCapital3:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Test_W8LR02_Coder_AdoptiveCapital3:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals if 3 >= 2 and 3 <= 2 then 20% else 0%
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_HomeResidence0:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeResidence0:
  definition result.habitual_home_value equals if 0 >= 3 then $100 else $0
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 18
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_HomeResidence1:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeResidence1:
  definition result.habitual_home_value equals if 2 >= 3 then $100 else $0
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 18
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8LR02_Coder_HomeResidence2:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeResidence2:
  definition result.habitual_home_value equals if 3 >= 3 then $100 else $0
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 18
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $95.00

#[test]
declaration scope Test_W8LR02_Coder_HomeResidence3:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeResidence3:
  definition result.habitual_home_value equals if 4 >= 3 then $100 else $0
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 18
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $95.00

#[test]
declaration scope Test_W8LR02_Coder_HomeOccupation0:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeOccupation0:
  definition result.habitual_home_value equals if 0 <= 12 then $100 else $0
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 18
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $95.00

#[test]
declaration scope Test_W8LR02_Coder_HomeOccupation1:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeOccupation1:
  definition result.habitual_home_value equals if 11 <= 12 then $100 else $0
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 18
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $95.00

#[test]
declaration scope Test_W8LR02_Coder_HomeOccupation2:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeOccupation2:
  definition result.habitual_home_value equals if 12 <= 12 then $100 else $0
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 18
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $95.00

#[test]
declaration scope Test_W8LR02_Coder_HomeOccupation3:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceHome

scope Test_W8LR02_Coder_HomeOccupation3:
  definition result.habitual_home_value equals if 13 <= 12 then $100 else $0
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 18
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  assertion result.habitual_home_reduction = $0.00
```

## Entradas que deben fallar por aserción · ADR 083 §2

Ejecutar cada ámbito `Reject_` por separado con `catala interpret --whole-program -s`.

```catala
declaration scope Reject_W8LR02_Coder_NegativeBusiness:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceBusiness

scope Reject_W8LR02_Coder_NegativeBusiness:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.net_business_value equals -$0.01
  definition result.wealth_tax_exemption equals true
  definition result.cultural_business equals false

declaration scope Reject_W8LR02_Coder_NoEquity:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Reject_W8LR02_Coder_NoEquity:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $0.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true

declaration scope Reject_W8LR02_Coder_ExcessFraction:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Reject_W8LR02_Coder_ExcessFraction:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $75.00
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $49.99
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true

declaration scope Reject_W8LR02_Coder_BelowZeroFraction:
  output result scope Isd_la_rioja_inheritance_assets.IsdLaRiojaInheritanceShares

scope Reject_W8LR02_Coder_BelowZeroFraction:
  definition result.business_relative_eligible equals true
  definition result.local_domiciles_kept equals true
  definition result.retention_without_impairment equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $24.99
  definition result.activity_debts equals $25.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.other_wealth_exemption_requirements equals true
  definition result.unlisted equals true
```
