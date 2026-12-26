> Using Ip_exempt_assets

# Oracle — W5-IP-03 (art. 4 LIP)

```catala
#[test]
declaration scope IpExemptAssets_site_age_zero_Oracle:
  output result scope Ip_exempt_assets.IpExemptAssets

scope IpExemptAssets_site_age_zero_Oracle:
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
declaration scope IpExemptAssets_site_age_below_50_years_Oracle:
  output result scope Ip_exempt_assets.IpExemptAssets

scope IpExemptAssets_site_age_below_50_years_Oracle:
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
declaration scope IpExemptAssets_site_age_at_50_years_Oracle:
  output result scope Ip_exempt_assets.IpExemptAssets

scope IpExemptAssets_site_age_at_50_years_Oracle:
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

#[test]
declaration scope IpExemptAssets_site_age_above_50_years_Oracle:
  output result scope Ip_exempt_assets.IpExemptAssets

scope IpExemptAssets_site_age_above_50_years_Oracle:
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

#[test]
declaration scope IpExemptAssets_deposit_zero_Oracle:
  output result scope Ip_exempt_assets.IpExemptAssets

scope IpExemptAssets_deposit_zero_Oracle:
  definition result.historical_heritage_asset_value equals $0.00
  definition result.historical_heritage_registered equals false
  definition result.within_archaeological_zone equals false
  definition result.within_historic_site_or_ensemble equals false
  definition result.protected_by_urban_planning_or_catalogue equals false
  definition result.site_asset_age_years equals 0
  definition result.regional_historical_heritage_asset_value equals $0.00
  definition result.regional_historical_heritage_registered equals false
  definition result.art_objects_value equals $100.00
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
declaration scope IpExemptAssets_deposit_below_3_years_Oracle:
  output result scope Ip_exempt_assets.IpExemptAssets

scope IpExemptAssets_deposit_below_3_years_Oracle:
  definition result.historical_heritage_asset_value equals $0.00
  definition result.historical_heritage_registered equals false
  definition result.within_archaeological_zone equals false
  definition result.within_historic_site_or_ensemble equals false
  definition result.protected_by_urban_planning_or_catalogue equals false
  definition result.site_asset_age_years equals 0
  definition result.regional_historical_heritage_asset_value equals $0.00
  definition result.regional_historical_heritage_registered equals false
  definition result.art_objects_value equals $100.00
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
declaration scope IpExemptAssets_deposit_at_3_years_Oracle:
  output result scope Ip_exempt_assets.IpExemptAssets

scope IpExemptAssets_deposit_at_3_years_Oracle:
  definition result.historical_heritage_asset_value equals $0.00
  definition result.historical_heritage_registered equals false
  definition result.within_archaeological_zone equals false
  definition result.within_historic_site_or_ensemble equals false
  definition result.protected_by_urban_planning_or_catalogue equals false
  definition result.site_asset_age_years equals 0
  definition result.regional_historical_heritage_asset_value equals $0.00
  definition result.regional_historical_heritage_registered equals false
  definition result.art_objects_value equals $100.00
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
declaration scope IpExemptAssets_deposit_above_3_years_Oracle:
  output result scope Ip_exempt_assets.IpExemptAssets

scope IpExemptAssets_deposit_above_3_years_Oracle:
  definition result.historical_heritage_asset_value equals $0.00
  definition result.historical_heritage_registered equals false
  definition result.within_archaeological_zone equals false
  definition result.within_historic_site_or_ensemble equals false
  definition result.protected_by_urban_planning_or_catalogue equals false
  definition result.site_asset_age_years equals 0
  definition result.regional_historical_heritage_asset_value equals $0.00
  definition result.regional_historical_heritage_registered equals false
  definition result.art_objects_value equals $100.00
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
declaration scope IpExemptAssets_archaeological_zone_protected_without_age_Oracle:
  output result scope Ip_exempt_assets.IpExemptAssets

scope IpExemptAssets_archaeological_zone_protected_without_age_Oracle:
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
