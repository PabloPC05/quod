> Using Isd_illes_balears_donation_heritage

# W8-IB-21 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB21_Zero:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_W8IB21_Zero:
  definition result.heritage_value equals $0.00
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.00

#[test]
declaration scope Test_W8IB21_Below:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_W8IB21_Below:
  definition result.heritage_value equals -$0.01
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.00

#[test]
declaration scope Test_W8IB21_Above:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_W8IB21_Above:
  definition result.heritage_value equals $0.01
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $0.01
  assertion result.historical_heritage_reduction_exact = 0.0095

#[test]
declaration scope Test_W8IB21_OtherHeritage:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_W8IB21_OtherHeritage:
  definition result.heritage_value equals $100.00
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $95.00
  assertion result.historical_heritage_reduction_exact = 95.0

#[test]
declaration scope Test_W8IB21_Local:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_W8IB21_Local:
  definition result.heritage_value equals $100.00
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $99.00
  assertion result.historical_heritage_reduction_exact = 99.0

#[test]
declaration scope Test_W8IB21_BothClassifications:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_W8IB21_BothClassifications:
  definition result.heritage_value equals $100.00
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $99.00
  assertion result.historical_heritage_reduction_exact = 99.0

#[test]
declaration scope Test_W8IB21_Unprotected:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_W8IB21_Unprotected:
  definition result.heritage_value equals $100.00
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB21_Unrelated:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_W8IB21_Unrelated:
  definition result.heritage_value equals $100.00
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals false
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB21_EarlyDisposal:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_W8IB21_EarlyDisposal:
  definition result.heritage_value equals $100.00
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals false
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB21_PublicDonation:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_W8IB21_PublicDonation:
  definition result.heritage_value equals $100.00
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals false
  definition result.qualifying_public_donation equals true
  assertion result.historical_heritage_reduction = $95.00
  assertion result.historical_heritage_reduction_exact = 95.0

#[test]
declaration scope Test_W8IB21_LocalPublicDonation:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_W8IB21_LocalPublicDonation:
  definition result.heritage_value equals $100.00
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals false
  definition result.qualifying_public_donation equals true
  assertion result.historical_heritage_reduction = $99.00
  assertion result.historical_heritage_reduction_exact = 99.0

#[test]
declaration scope Test_W8IB21_PublicStillRequiresKinship:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_W8IB21_PublicStillRequiresKinship:
  definition result.heritage_value equals $100.00
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals false
  definition result.permanence_met equals false
  definition result.qualifying_public_donation equals true
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0
```
