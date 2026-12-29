> Using Isd_illes_balears_donation_farm

# W8-IB-22 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB22_Zero:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_Zero:
  definition result.farm_value equals $0.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB22_Below:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_Below:
  definition result.farm_value equals -$0.01
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB22_Above:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_Above:
  definition result.farm_value equals $0.01
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $0.01
  assertion result.farm_reduction_exact = 0.01

#[test]
declaration scope Test_W8IB22_MembersZero:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_MembersZero:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB22_IncomeZero:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_IncomeZero:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.0
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB22_MembersBelow:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_MembersBelow:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.4999
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB22_IncomeBelow:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_IncomeBelow:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.4999
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB22_MembersAt:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_MembersAt:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $100.00
  assertion result.farm_reduction_exact = 100.0

#[test]
declaration scope Test_W8IB22_IncomeAt:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_IncomeAt:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB22_MembersAbove:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_MembersAbove:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5001
  assertion result.farm_reduction = $100.00
  assertion result.farm_reduction_exact = 100.0

#[test]
declaration scope Test_W8IB22_IncomeAbove:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_IncomeAbove:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $100.00
  assertion result.farm_reduction_exact = 100.0

#[test]
declaration scope Test_W8IB22_AreaZero:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_AreaZero:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $20.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $120.00
  assertion result.farm_reduction_exact = 120.0

#[test]
declaration scope Test_W8IB22_AreaBelow:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_AreaBelow:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $20.00
  definition result.accessory_area equals 129.99
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $120.00
  assertion result.farm_reduction_exact = 120.0

#[test]
declaration scope Test_W8IB22_AreaAt:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_AreaAt:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $20.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $120.00
  assertion result.farm_reduction_exact = 120.0

#[test]
declaration scope Test_W8IB22_AreaAbove:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_AreaAbove:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $20.00
  definition result.accessory_area equals 130.01
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $100.00
  assertion result.farm_reduction_exact = 100.0

#[test]
declaration scope Test_W8IB22_Professional:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_Professional:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $100.00
  assertion result.farm_reduction_exact = 100.0

#[test]
declaration scope Test_W8IB22_Partner:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_Partner:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals true
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $100.00
  assertion result.farm_reduction_exact = 100.0

#[test]
declaration scope Test_W8IB22_OtherKinship:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_OtherKinship:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals false
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $20.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB22_OutsideIslands:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_OutsideIslands:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals false
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $20.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB22_Unaffected:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_Unaffected:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals false
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $20.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB22_EarlyDisposal:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_W8IB22_EarlyDisposal:
  definition result.farm_value equals $100.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals false
  definition result.accessory_home_value equals $20.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```
