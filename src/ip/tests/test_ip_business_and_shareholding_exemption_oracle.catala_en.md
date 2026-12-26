> Using Ip_business_and_shareholding_exemption

# Oracle — W5-IP-04 (art. 4.8 LIP)

```catala
#[test]
declaration scope IpShareholdingExemption_individual_stake_zero_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_individual_stake_zero_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.0
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $40.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false
  assertion result.exempt_proportion = 0.4
  assertion result.shareholding_exempt_value = $0.00

#[test]
declaration scope IpShareholdingExemption_individual_stake_below_5_percent_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_individual_stake_below_5_percent_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.04
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $40.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false
  assertion result.exempt_proportion = 0.4
  assertion result.shareholding_exempt_value = $0.00

#[test]
declaration scope IpShareholdingExemption_individual_stake_at_5_percent_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_individual_stake_at_5_percent_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.05
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $40.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true
  assertion result.exempt_proportion = 0.4
  assertion result.shareholding_exempt_value = $40.00

#[test]
declaration scope IpShareholdingExemption_individual_stake_above_5_percent_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_individual_stake_above_5_percent_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.06
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $40.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true
  assertion result.exempt_proportion = 0.4
  assertion result.shareholding_exempt_value = $40.00

#[test]
declaration scope IpShareholdingExemption_family_stake_zero_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_family_stake_zero_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.0
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals false
  definition result.director_remuneration equals $0.00
  definition result.business_and_professional_income equals $0.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals true
  definition result.business_assets_net_of_debts_value equals $25.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false
  assertion result.exempt_proportion = 0.25
  assertion result.shareholding_exempt_value = $0.00

#[test]
declaration scope IpShareholdingExemption_family_stake_below_20_percent_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_family_stake_below_20_percent_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.0
  definition result.family_group_stake equals 0.19
  definition result.taxpayer_directs_entity equals false
  definition result.director_remuneration equals $0.00
  definition result.business_and_professional_income equals $0.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals true
  definition result.business_assets_net_of_debts_value equals $25.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false
  assertion result.exempt_proportion = 0.25
  assertion result.shareholding_exempt_value = $0.00

#[test]
declaration scope IpShareholdingExemption_family_stake_at_20_percent_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_family_stake_at_20_percent_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.0
  definition result.family_group_stake equals 0.20
  definition result.taxpayer_directs_entity equals false
  definition result.director_remuneration equals $0.00
  definition result.business_and_professional_income equals $0.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals true
  definition result.business_assets_net_of_debts_value equals $25.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true
  assertion result.exempt_proportion = 0.25
  assertion result.shareholding_exempt_value = $25.00

#[test]
declaration scope IpShareholdingExemption_family_stake_above_20_percent_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_family_stake_above_20_percent_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.0
  definition result.family_group_stake equals 0.21
  definition result.taxpayer_directs_entity equals false
  definition result.director_remuneration equals $0.00
  definition result.business_and_professional_income equals $0.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals true
  definition result.business_assets_net_of_debts_value equals $25.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true
  assertion result.exempt_proportion = 0.25
  assertion result.shareholding_exempt_value = $25.00

#[test]
declaration scope IpShareholdingExemption_remuneration_ratio_zero_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_remuneration_ratio_zero_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.05
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $0.00
  definition result.business_and_professional_income equals $10000.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $100.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false
  assertion result.exempt_proportion = 1.0
  assertion result.shareholding_exempt_value = $0.00

#[test]
declaration scope IpShareholdingExemption_remuneration_ratio_below_50_percent_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_remuneration_ratio_below_50_percent_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.05
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $4900.00
  definition result.business_and_professional_income equals $10000.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $100.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false
  assertion result.exempt_proportion = 1.0
  assertion result.shareholding_exempt_value = $0.00

#[test]
declaration scope IpShareholdingExemption_remuneration_ratio_at_50_percent_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_remuneration_ratio_at_50_percent_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.05
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $5000.00
  definition result.business_and_professional_income equals $10000.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $100.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false
  assertion result.exempt_proportion = 1.0
  assertion result.shareholding_exempt_value = $0.00

#[test]
declaration scope IpShareholdingExemption_remuneration_ratio_above_50_percent_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_remuneration_ratio_above_50_percent_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.05
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $5100.00
  definition result.business_and_professional_income equals $10000.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $100.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true
  assertion result.exempt_proportion = 1.0
  assertion result.shareholding_exempt_value = $100.00

#[test]
declaration scope IpBusinessAssetsExemption_main_income_tie_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpBusinessAssetsExemption

scope IpBusinessAssetsExemption_main_income_tie_Oracle:
  definition result.business_assets_value equals $120.00
  definition result.activity_exercised_habitually_personally_and_directly equals true
  definition result.activity_income equals $100.00
  definition result.other_income_excluding_participation_remuneration equals $100.00
  definition result.spouse_common_assets_used_in_activity equals false
  assertion result.activity_is_main_income_source = false
  assertion result.business_assets_exempt_value = $0.00

#[test]
declaration scope IpBusinessAssetsExemption_spouse_common_assets_used_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpBusinessAssetsExemption

scope IpBusinessAssetsExemption_spouse_common_assets_used_Oracle:
  definition result.business_assets_value equals $120.00
  definition result.activity_exercised_habitually_personally_and_directly equals true
  definition result.activity_income equals $101.00
  definition result.other_income_excluding_participation_remuneration equals $100.00
  definition result.spouse_common_assets_used_in_activity equals true
  assertion result.activity_is_main_income_source = true
  assertion result.business_assets_exempt_value = $120.00

#[test]
declaration scope IpShareholdingExemption_zero_entity_net_equity_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_zero_entity_net_equity_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.05
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $0.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.exempt_proportion = 0.0
  assertion result.shareholding_exempt_value = $0.00

#[test]
declaration scope IpShareholdingExemption_zero_income_denominator_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_zero_income_denominator_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.05
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $0.00
  definition result.business_and_professional_income equals $0.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false
  assertion result.shareholding_exempt_value = $0.00

#[test]
declaration scope IpShareholdingExemption_single_rounding_decimal_ratio_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_single_rounding_decimal_ratio_Oracle:
  definition result.shareholding_value equals $101.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.05
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $1.00
  definition result.entity_net_equity_value equals $3.00
  definition result.shares_valued_per_article_16_1 equals $101.00
  assertion result.exempt_proportion > 0.333333333333333333
  assertion result.exempt_proportion < 0.333333333333333334
  assertion result.shareholding_exempt_value = $33.67

#[test]
declaration scope IpShareholdingExemption_asset_management_days_zero_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_asset_management_days_zero_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals true
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0.05
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $100.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true

#[test]
declaration scope IpShareholdingExemption_asset_management_days_89_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_asset_management_days_89_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals true
  definition result.asset_management_days equals 89
  definition result.taxpayer_individual_stake equals 0.05
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $100.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true

#[test]
declaration scope IpShareholdingExemption_asset_management_days_90_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_asset_management_days_90_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals true
  definition result.asset_management_days equals 90
  definition result.taxpayer_individual_stake equals 0.05
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $100.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true

#[test]
declaration scope IpShareholdingExemption_asset_management_days_91_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_asset_management_days_91_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals true
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 0.05
  definition result.family_group_stake equals 0.0
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $100.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false
#[test]
declaration scope IpShareholdingExemption_personal_work_income_denominator_Oracle:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope IpShareholdingExemption_personal_work_income_denominator_Oracle:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 5%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $5100.00
  definition result.business_and_professional_income equals $10000.00
  definition result.personal_work_income equals $10000.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $100.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false
  assertion result.exempt_proportion = 1.0
  assertion result.shareholding_exempt_value = $0.00

```
