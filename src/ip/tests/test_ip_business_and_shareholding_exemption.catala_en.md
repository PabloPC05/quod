> Module Test_Ip_business_and_shareholding_exemption
> Using Ip_business_and_shareholding_exemption

# Tests (Coder) — W5-IP-04 Exención de los bienes afectos a la actividad y de las participaciones en entidades (art. 4.8)

```catala
#[test]
declaration scope Test_W5IP04_Individual_Stake_0:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Individual_Stake_0:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 4.99%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false

#[test]
declaration scope Test_W5IP04_Individual_Stake_1:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Individual_Stake_1:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 5%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true

#[test]
declaration scope Test_W5IP04_Individual_Stake_2:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Individual_Stake_2:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 5.01%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true

#[test]
declaration scope Test_W5IP04_Family_Stake_0:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Family_Stake_0:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 0%
  definition result.family_group_stake equals 19.99%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false

#[test]
declaration scope Test_W5IP04_Family_Stake_1:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Family_Stake_1:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 0%
  definition result.family_group_stake equals 20%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true

#[test]
declaration scope Test_W5IP04_Family_Stake_2:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Family_Stake_2:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 0%
  definition result.family_group_stake equals 20.01%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true

#[test]
declaration scope Test_W5IP04_Direction_Remuneration_0:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Direction_Remuneration_0:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 5%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $49.99
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false

#[test]
declaration scope Test_W5IP04_Direction_Remuneration_1:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Direction_Remuneration_1:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 5%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $50.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false

#[test]
declaration scope Test_W5IP04_Direction_Remuneration_2:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Direction_Remuneration_2:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 5%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $50.01
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true

#[test]
declaration scope Test_W5IP04_Direction_Remuneration_3:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Direction_Remuneration_3:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 5%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $50.02
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true

#[test]
declaration scope Test_W5IP04_Asset_Management_Days_0:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Asset_Management_Days_0:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals true
  definition result.asset_management_days equals 89
  definition result.taxpayer_individual_stake equals 5%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true

#[test]
declaration scope Test_W5IP04_Asset_Management_Days_1:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Asset_Management_Days_1:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals true
  definition result.asset_management_days equals 90
  definition result.taxpayer_individual_stake equals 5%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = true

#[test]
declaration scope Test_W5IP04_Asset_Management_Days_2:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Asset_Management_Days_2:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals true
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 5%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false

#[test]
declaration scope Test_W5IP04_Asset_Management_Days_3:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Asset_Management_Days_3:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals true
  definition result.asset_management_days equals 92
  definition result.taxpayer_individual_stake equals 5%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $60.00
  definition result.business_and_professional_income equals $100.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $50.00
  definition result.entity_net_equity_value equals $100.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false

#[test]
declaration scope Test_W5IP04_Zero_Divisors:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Zero_Divisors:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 91
  definition result.taxpayer_individual_stake equals 5%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals true
  definition result.director_remuneration equals $0.00
  definition result.business_and_professional_income equals $0.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $0.00
  definition result.entity_net_equity_value equals $0.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.exempt_proportion = 0.0
  assertion result.shareholding_exempt_value = $0.00

#[test]
declaration scope Test_W5IP04_Business_Exemption:
  output result scope Ip_business_and_shareholding_exemption.IpBusinessAssetsExemption

scope Test_W5IP04_Business_Exemption:
  definition result.business_assets_value equals $80.00
  definition result.activity_exercised_habitually_personally_and_directly equals true
  definition result.activity_income equals $101.00
  definition result.other_income_excluding_participation_remuneration equals $100.00
  definition result.spouse_common_assets_used_in_activity equals false
  assertion result.activity_is_main_income_source = true
  assertion result.business_assets_exempt_value = $80.00
#[test]
declaration scope Test_W5IP04_Individual_Stake_Zero:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Individual_Stake_Zero:
  definition result.shareholding_value equals $100.00
  definition result.entity_is_asset_management_company equals false
  definition result.asset_management_days equals 0
  definition result.taxpayer_individual_stake equals 0%
  definition result.family_group_stake equals 0%
  definition result.taxpayer_directs_entity equals false
  definition result.director_remuneration equals $0.00
  definition result.business_and_professional_income equals $0.00
  definition result.personal_work_income equals $0.00
  definition result.family_group_member_directs_and_is_remunerated equals false
  definition result.business_assets_net_of_debts_value equals $0.00
  definition result.entity_net_equity_value equals $0.00
  definition result.shares_valued_per_article_16_1 equals $100.00
  assertion result.shareholding_conditions_met = false
#[test]
declaration scope Test_W5IP04_Personal_Work_Income_In_Denominator:
  output result scope Ip_business_and_shareholding_exemption.IpShareholdingExemption

scope Test_W5IP04_Personal_Work_Income_In_Denominator:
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
