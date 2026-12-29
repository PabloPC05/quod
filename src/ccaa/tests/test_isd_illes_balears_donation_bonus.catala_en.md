> Using Isd_illes_balears_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-IB-26 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB26_GrossZero:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_GrossZero:
  definition result.gross_tax equals $0.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_GrossBelow:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_GrossBelow:
  definition result.gross_tax equals -$0.01
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_GrossAt:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_GrossAt:
  definition result.gross_tax equals $0.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_GrossAbove:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_GrossAbove:
  definition result.gross_tax equals $0.01
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_ValueZero:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_ValueZero:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $0.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $35.00
  assertion result.tax_after_bonuses = $115.00

#[test]
declaration scope Test_W8IB26_ValueBelow:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_ValueBelow:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $299,999.99
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $35.00
  assertion result.tax_after_bonuses = $115.00

#[test]
declaration scope Test_W8IB26_ValueAt:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_ValueAt:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $35.00
  assertion result.tax_after_bonuses = $115.00

#[test]
declaration scope Test_W8IB26_ValueAbove:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_ValueAbove:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.01
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_Age0:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_Age0:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 0
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_Age64:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_Age64:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 64
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_Age65:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_Age65:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 65
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_Age66:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_Age66:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $35.00
  assertion result.tax_after_bonuses = $115.00

#[test]
declaration scope Test_W8IB26_DisabilityZero:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_DisabilityZero:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 65
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_DisabilityBelow:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_DisabilityBelow:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 65
  definition result.disability_rate equals 0.6499
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_DisabilityAt:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_DisabilityAt:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 65
  definition result.disability_rate equals 0.65
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $35.00
  assertion result.tax_after_bonuses = $115.00

#[test]
declaration scope Test_W8IB26_DisabilityAbove:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_DisabilityAbove:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 65
  definition result.disability_rate equals 0.6501
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $35.00
  assertion result.tax_after_bonuses = $115.00

#[test]
declaration scope Test_W8IB26_GroupI:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_GroupI:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupI
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_GroupII:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_GroupII:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_GroupIII:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_GroupIII:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $35.00
  assertion result.tax_after_bonuses = $115.00

#[test]
declaration scope Test_W8IB26_GroupIV:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_GroupIV:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIV
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $36.50
  assertion result.tax_after_bonuses = $113.50

#[test]
declaration scope Test_W8IB26_NoExcess:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_NoExcess:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals false
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_LaterTransfer:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_LaterTransfer:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals false
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_TenYearsFailed:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_TenYearsFailed:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals false
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $150.00

#[test]
declaration scope Test_W8IB26_Limited:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_Limited:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $140.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $20.00
  assertion result.tax_after_bonuses = $0.00

#[test]
declaration scope Test_W8IB26_Exhausted:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_Exhausted:
  definition result.gross_tax equals $100.00
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $170.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $0.00

#[test]
declaration scope Test_W8IB26_ExactShare:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_W8IB26_ExactShare:
  definition result.gross_tax equals $0.02
  definition result.tax_liability equals $160.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.01
  assertion result.tax_after_bonuses = $149.99
```
