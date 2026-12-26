> Module Test_Ip_exempt_assets
> Using Ip_exempt_assets

# Tests (Coder) — W5-IP-03 Bienes y derechos exentos del art. 4.1 a 4.7: patrimonio histórico, arte, ajuar, previsión social y derechos del autor

```catala
#[test]
declaration scope Test_W5IP03_Age_0:
  output result scope Ip_exempt_assets.IpExemptAssets

scope Test_W5IP03_Age_0:
  definition result.historical_heritage_asset_value equals $100.00
  definition result.historical_heritage_registered equals true
  definition result.within_archaeological_zone equals false
  definition result.within_historic_site_or_ensemble equals true
  definition result.protected_by_urban_planning_or_catalogue equals true
  definition result.site_asset_age_years equals 49
  definition result.regional_historical_heritage_asset_value equals $0.00
  definition result.regional_historical_heritage_registered equals false
  definition result.art_objects_value equals $0.00
  definition result.art_objects_below_ley_16_1985_26_4_threshold equals false
  definition result.art_objects_deposited_in_museum equals true
  definition result.deposit_years equals 2
  definition result.artwork_owned_by_author equals false
  definition result.household_goods_value equals $0.00
  definition result.pension_plan_rights_value equals $0.00
  definition result.insured_prevision_plan_rights_value equals $0.00
  definition result.company_prevision_plan_rights_value equals $0.00
  definition result.collective_insurance_pension_commitments_value equals $0.00
  definition result.dependency_insurance_rights_value equals $0.00
  definition result.pan_european_pension_rights_value equals $0.00
  definition result.intellectual_property_rights_value equals $0.00
  definition result.industrial_property_rights_value equals $0.00
  definition result.industrial_property_affected_to_business equals false
  definition result.non_resident_exempt_securities_value equals $0.00
  assertion result.exempt_assets_value = $0.00

#[test]
declaration scope Test_W5IP03_Age_1:
  output result scope Ip_exempt_assets.IpExemptAssets

scope Test_W5IP03_Age_1:
  definition result.historical_heritage_asset_value equals $100.00
  definition result.historical_heritage_registered equals true
  definition result.within_archaeological_zone equals false
  definition result.within_historic_site_or_ensemble equals true
  definition result.protected_by_urban_planning_or_catalogue equals true
  definition result.site_asset_age_years equals 50
  definition result.regional_historical_heritage_asset_value equals $0.00
  definition result.regional_historical_heritage_registered equals false
  definition result.art_objects_value equals $0.00
  definition result.art_objects_below_ley_16_1985_26_4_threshold equals false
  definition result.art_objects_deposited_in_museum equals true
  definition result.deposit_years equals 3
  definition result.artwork_owned_by_author equals false
  definition result.household_goods_value equals $0.00
  definition result.pension_plan_rights_value equals $0.00
  definition result.insured_prevision_plan_rights_value equals $0.00
  definition result.company_prevision_plan_rights_value equals $0.00
  definition result.collective_insurance_pension_commitments_value equals $0.00
  definition result.dependency_insurance_rights_value equals $0.00
  definition result.pan_european_pension_rights_value equals $0.00
  definition result.intellectual_property_rights_value equals $0.00
  definition result.industrial_property_rights_value equals $0.00
  definition result.industrial_property_affected_to_business equals false
  definition result.non_resident_exempt_securities_value equals $0.00
  assertion result.exempt_assets_value = $100.00

#[test]
declaration scope Test_W5IP03_Age_2:
  output result scope Ip_exempt_assets.IpExemptAssets

scope Test_W5IP03_Age_2:
  definition result.historical_heritage_asset_value equals $100.00
  definition result.historical_heritage_registered equals true
  definition result.within_archaeological_zone equals false
  definition result.within_historic_site_or_ensemble equals true
  definition result.protected_by_urban_planning_or_catalogue equals true
  definition result.site_asset_age_years equals 51
  definition result.regional_historical_heritage_asset_value equals $0.00
  definition result.regional_historical_heritage_registered equals false
  definition result.art_objects_value equals $0.00
  definition result.art_objects_below_ley_16_1985_26_4_threshold equals false
  definition result.art_objects_deposited_in_museum equals true
  definition result.deposit_years equals 4
  definition result.artwork_owned_by_author equals false
  definition result.household_goods_value equals $0.00
  definition result.pension_plan_rights_value equals $0.00
  definition result.insured_prevision_plan_rights_value equals $0.00
  definition result.company_prevision_plan_rights_value equals $0.00
  definition result.collective_insurance_pension_commitments_value equals $0.00
  definition result.dependency_insurance_rights_value equals $0.00
  definition result.pan_european_pension_rights_value equals $0.00
  definition result.intellectual_property_rights_value equals $0.00
  definition result.industrial_property_rights_value equals $0.00
  definition result.industrial_property_affected_to_business equals false
  definition result.non_resident_exempt_securities_value equals $0.00
  assertion result.exempt_assets_value = $100.00

#[test]
declaration scope Test_W5IP03_Art_Objects_Threshold_0:
  output result scope Ip_exempt_assets.IpExemptAssets

scope Test_W5IP03_Art_Objects_Threshold_0:
  definition result.historical_heritage_asset_value equals $0.00
  definition result.historical_heritage_registered equals false
  definition result.within_archaeological_zone equals false
  definition result.within_historic_site_or_ensemble equals false
  definition result.protected_by_urban_planning_or_catalogue equals false
  definition result.site_asset_age_years equals 0
  definition result.regional_historical_heritage_asset_value equals $0.00
  definition result.regional_historical_heritage_registered equals false
  definition result.art_objects_value equals $200.00
  definition result.art_objects_below_ley_16_1985_26_4_threshold equals false
  definition result.art_objects_deposited_in_museum equals false
  definition result.deposit_years equals 0
  definition result.artwork_owned_by_author equals false
  definition result.household_goods_value equals $0.00
  definition result.pension_plan_rights_value equals $0.00
  definition result.insured_prevision_plan_rights_value equals $0.00
  definition result.company_prevision_plan_rights_value equals $0.00
  definition result.collective_insurance_pension_commitments_value equals $0.00
  definition result.dependency_insurance_rights_value equals $0.00
  definition result.pan_european_pension_rights_value equals $0.00
  definition result.intellectual_property_rights_value equals $0.00
  definition result.industrial_property_rights_value equals $0.00
  definition result.industrial_property_affected_to_business equals false
  definition result.non_resident_exempt_securities_value equals $0.00
  assertion result.exempt_assets_value = $0.00

#[test]
declaration scope Test_W5IP03_Art_Objects_Threshold_1:
  output result scope Ip_exempt_assets.IpExemptAssets

scope Test_W5IP03_Art_Objects_Threshold_1:
  definition result.historical_heritage_asset_value equals $0.00
  definition result.historical_heritage_registered equals false
  definition result.within_archaeological_zone equals false
  definition result.within_historic_site_or_ensemble equals false
  definition result.protected_by_urban_planning_or_catalogue equals false
  definition result.site_asset_age_years equals 0
  definition result.regional_historical_heritage_asset_value equals $0.00
  definition result.regional_historical_heritage_registered equals false
  definition result.art_objects_value equals $200.00
  definition result.art_objects_below_ley_16_1985_26_4_threshold equals true
  definition result.art_objects_deposited_in_museum equals false
  definition result.deposit_years equals 0
  definition result.artwork_owned_by_author equals false
  definition result.household_goods_value equals $0.00
  definition result.pension_plan_rights_value equals $0.00
  definition result.insured_prevision_plan_rights_value equals $0.00
  definition result.company_prevision_plan_rights_value equals $0.00
  definition result.collective_insurance_pension_commitments_value equals $0.00
  definition result.dependency_insurance_rights_value equals $0.00
  definition result.pan_european_pension_rights_value equals $0.00
  definition result.intellectual_property_rights_value equals $0.00
  definition result.industrial_property_rights_value equals $0.00
  definition result.industrial_property_affected_to_business equals false
  definition result.non_resident_exempt_securities_value equals $0.00
  assertion result.exempt_assets_value = $200.00
#[test]
declaration scope Test_W5IP03_Zero_Age_And_Deposit_Duration:
  output result scope Ip_exempt_assets.IpExemptAssets

scope Test_W5IP03_Zero_Age_And_Deposit_Duration:
  definition result.historical_heritage_asset_value equals $100.00
  definition result.historical_heritage_registered equals true
  definition result.within_archaeological_zone equals false
  definition result.within_historic_site_or_ensemble equals true
  definition result.protected_by_urban_planning_or_catalogue equals true
  definition result.site_asset_age_years equals 0
  definition result.regional_historical_heritage_asset_value equals $0.00
  definition result.regional_historical_heritage_registered equals false
  definition result.art_objects_value equals $0.00
  definition result.art_objects_below_ley_16_1985_26_4_threshold equals false
  definition result.art_objects_deposited_in_museum equals true
  definition result.deposit_years equals 0
  definition result.artwork_owned_by_author equals false
  definition result.household_goods_value equals $0.00
  definition result.pension_plan_rights_value equals $0.00
  definition result.insured_prevision_plan_rights_value equals $0.00
  definition result.company_prevision_plan_rights_value equals $0.00
  definition result.collective_insurance_pension_commitments_value equals $0.00
  definition result.dependency_insurance_rights_value equals $0.00
  definition result.pan_european_pension_rights_value equals $0.00
  definition result.intellectual_property_rights_value equals $0.00
  definition result.industrial_property_rights_value equals $0.00
  definition result.industrial_property_affected_to_business equals false
  definition result.non_resident_exempt_securities_value equals $0.00
  assertion result.exempt_assets_value = $0.00
#[test]
declaration scope Test_W5IP03_Archaeological_Zone_Protected_Without_Age:
  output result scope Ip_exempt_assets.IpExemptAssets

scope Test_W5IP03_Archaeological_Zone_Protected_Without_Age:
  definition result.historical_heritage_asset_value equals $100.00
  definition result.historical_heritage_registered equals true
  definition result.within_archaeological_zone equals true
  definition result.within_historic_site_or_ensemble equals false
  definition result.protected_by_urban_planning_or_catalogue equals true
  definition result.site_asset_age_years equals 0
  definition result.regional_historical_heritage_asset_value equals $0.00
  definition result.regional_historical_heritage_registered equals false
  definition result.art_objects_value equals $0.00
  definition result.art_objects_below_ley_16_1985_26_4_threshold equals false
  definition result.art_objects_deposited_in_museum equals false
  definition result.deposit_years equals 0
  definition result.artwork_owned_by_author equals false
  definition result.household_goods_value equals $0.00
  definition result.pension_plan_rights_value equals $0.00
  definition result.insured_prevision_plan_rights_value equals $0.00
  definition result.company_prevision_plan_rights_value equals $0.00
  definition result.collective_insurance_pension_commitments_value equals $0.00
  definition result.dependency_insurance_rights_value equals $0.00
  definition result.pan_european_pension_rights_value equals $0.00
  definition result.intellectual_property_rights_value equals $0.00
  definition result.industrial_property_rights_value equals $0.00
  definition result.industrial_property_affected_to_business equals false
  definition result.non_resident_exempt_securities_value equals $0.00
  assertion result.exempt_assets_value = $100.00

```
