> Using Isd_extremadura_donation_sponsorship

# W8-EX-12 · ISD 2026 · Extremadura · Donaciones · patrocinio deportivo · Oracle

Arts. 29 y 11 quinquies. Se aplica el 100 % hasta el saldo de 2.500 € por donante. El llamador selecciona el año y el donante del consumo previo. Se contrasta el reinicio del límite con saldo consumido cero.

```catala
#[test]
declaration scope Test_W8EX12_GiftNegative_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_GiftNegative_Oracle:
  definition result.gift_amount equals (-$0.01)
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $0.00
  assertion result.sponsorship_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX12_GiftZero_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_GiftZero_Oracle:
  definition result.gift_amount equals $0.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $0.00
  assertion result.sponsorship_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX12_GiftCent_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_GiftCent_Oracle:
  definition result.gift_amount equals $0.01
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $0.01
  assertion result.sponsorship_reduction_exact = 0.01
```

```catala
#[test]
declaration scope Test_W8EX12_GiftBelow_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_GiftBelow_Oracle:
  definition result.gift_amount equals $2,499.99
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $2,499.99
  assertion result.sponsorship_reduction_exact = 2499.99
```

```catala
#[test]
declaration scope Test_W8EX12_GiftEqual_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_GiftEqual_Oracle:
  definition result.gift_amount equals $2,500.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $2,500.00
  assertion result.sponsorship_reduction_exact = 2500.0
```

```catala
#[test]
declaration scope Test_W8EX12_GiftAbove_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_GiftAbove_Oracle:
  definition result.gift_amount equals $2,500.01
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $2,500.00
  assertion result.sponsorship_reduction_exact = 2500.0
```

```catala
#[test]
declaration scope Test_W8EX12_NewYear_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_NewYear_Oracle:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $100.00
  assertion result.sponsorship_reduction_exact = 100.0
```

```catala
#[test]
declaration scope Test_W8EX12_Partial_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_Partial_Oracle:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $2,450.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $50.00
  assertion result.sponsorship_reduction_exact = 50.0
```

```catala
#[test]
declaration scope Test_W8EX12_CentLeft_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_CentLeft_Oracle:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $2,499.99
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $0.01
  assertion result.sponsorship_reduction_exact = 0.01
```

```catala
#[test]
declaration scope Test_W8EX12_Exhausted_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_Exhausted_Oracle:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $2,500.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $0.00
  assertion result.sponsorship_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX12_Exceeded_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_Exceeded_Oracle:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $2,500.01
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $0.00
  assertion result.sponsorship_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX12_Exclusion_qualifying_extremadura_athlete_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_Exclusion_qualifying_extremadura_athlete_Oracle:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals false
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $0.00
  assertion result.sponsorship_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX12_Exclusion_excluded_relationship_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_Exclusion_excluded_relationship_Oracle:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals true
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $0.00
  assertion result.sponsorship_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX12_Exclusion_timely_filing_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_Exclusion_timely_filing_Oracle:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals false
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction = $0.00
  assertion result.sponsorship_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX12_Exclusion_payment_valid_Oracle:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope Test_W8EX12_Exclusion_payment_valid_Oracle:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals false
  assertion result.sponsorship_reduction = $0.00
  assertion result.sponsorship_reduction_exact = 0.0
```
