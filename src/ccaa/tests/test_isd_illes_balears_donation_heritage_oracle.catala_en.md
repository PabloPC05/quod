> Using Isd_illes_balears_donation_heritage

# W8-IB-21 · ISD 2026 · Illes Balears · Donaciones · patrimonio histórico

Arts. 46 y 47. Los importes exactos sobre 100,07 € son 99,0693 € para patrimonio balear y 95,0665 € para el resto protegido. Una donación pública admisible dispensa de la permanencia de cinco años.

```catala
#[test]
declaration scope Test_IB21_Negative_Oracle:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_IB21_Negative_Oracle:
  definition result.heritage_value equals -$0.01
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB21_Zero_Oracle:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_IB21_Zero_Oracle:
  definition result.heritage_value equals $0.00
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB21_Cent_Oracle:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_IB21_Cent_Oracle:
  definition result.heritage_value equals $0.01
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $0.01
  assertion result.historical_heritage_reduction_exact = 0.0099
```

```catala
#[test]
declaration scope Test_IB21_Balearic_Oracle:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_IB21_Balearic_Oracle:
  definition result.heritage_value equals $100.07
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $99.07
  assertion result.historical_heritage_reduction_exact = 99.0693
```

```catala
#[test]
declaration scope Test_IB21_OtherHeritage_Oracle:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_IB21_OtherHeritage_Oracle:
  definition result.heritage_value equals $100.07
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $95.07
  assertion result.historical_heritage_reduction_exact = 95.0665
```

```catala
#[test]
declaration scope Test_IB21_EarlyLoss_Oracle:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_IB21_EarlyLoss_Oracle:
  definition result.heritage_value equals $100.07
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals false
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB21_PublicDonation_Oracle:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_IB21_PublicDonation_Oracle:
  definition result.heritage_value equals $100.07
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals false
  definition result.qualifying_public_donation equals true
  assertion result.historical_heritage_reduction = $99.07
  assertion result.historical_heritage_reduction_exact = 99.0693
```

```catala
#[test]
declaration scope Test_IB21_OtherPublicDonation_Oracle:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_IB21_OtherPublicDonation_Oracle:
  definition result.heritage_value equals $100.07
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals false
  definition result.qualifying_public_donation equals true
  assertion result.historical_heritage_reduction = $95.07
  assertion result.historical_heritage_reduction_exact = 95.0665
```

```catala
#[test]
declaration scope Test_IB21_Unprotected_Oracle:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_IB21_Unprotected_Oracle:
  definition result.heritage_value equals $100.07
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB21_Unrelated_Oracle:
  output result scope Isd_illes_balears_donation_heritage.BalearicIslandsIsdDonationHeritage

scope Test_IB21_Unrelated_Oracle:
  definition result.heritage_value equals $100.07
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals false
  definition result.permanence_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0
```
