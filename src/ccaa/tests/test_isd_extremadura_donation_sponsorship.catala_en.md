> Using Isd_extremadura_donation_sponsorship

# W8-EX-12 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipGift0Below:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipGift0Below:
  definition result.gift_amount equals -$0.01
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction_exact = 0.0
  assertion result.sponsorship_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipGift0At:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipGift0At:
  definition result.gift_amount equals $0.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction_exact = 0.0
  assertion result.sponsorship_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipGift0Above:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipGift0Above:
  definition result.gift_amount equals $0.01
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction_exact = 0.01
  assertion result.sponsorship_reduction = $0.01
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipGift2500Below:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipGift2500Below:
  definition result.gift_amount equals $2,499.99
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction_exact = 2499.99
  assertion result.sponsorship_reduction = $2,499.99
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipGift2500At:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipGift2500At:
  definition result.gift_amount equals $2,500.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction_exact = 2500.0
  assertion result.sponsorship_reduction = $2,500.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipGift2500Above:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipGift2500Above:
  definition result.gift_amount equals $2,500.01
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction_exact = 2500.0
  assertion result.sponsorship_reduction = $2,500.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipPriorBelow:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipPriorBelow:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $2,499.99
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction_exact = 0.01
  assertion result.sponsorship_reduction = $0.01
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipPriorAt:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipPriorAt:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $2,500.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction_exact = 0.0
  assertion result.sponsorship_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipPriorAbove:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipPriorAbove:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $2,500.01
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction_exact = 0.0
  assertion result.sponsorship_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipDeniedQualifyingExtremaduraAthlete:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipDeniedQualifyingExtremaduraAthlete:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals false
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction_exact = 0.0
  assertion result.sponsorship_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipDeniedExcludedRelationship:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipDeniedExcludedRelationship:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals true
  definition result.timely_filing equals true
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction_exact = 0.0
  assertion result.sponsorship_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipDeniedTimelyFiling:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipDeniedTimelyFiling:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals false
  definition result.payment_valid equals true
  assertion result.sponsorship_reduction_exact = 0.0
  assertion result.sponsorship_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationSponsorshipDeniedPaymentValid:
  output result scope Isd_extremadura_donation_sponsorship.ExtremaduraIsdDonationSponsorship

scope TestExtremaduraIsdDonationSponsorshipDeniedPaymentValid:
  definition result.gift_amount equals $100.00
  definition result.already_reduced_this_year equals $0.00
  definition result.qualifying_extremadura_athlete equals true
  definition result.excluded_relationship equals false
  definition result.timely_filing equals true
  definition result.payment_valid equals false
  assertion result.sponsorship_reduction_exact = 0.0
  assertion result.sponsorship_reduction = $0.00
```
