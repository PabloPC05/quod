> Using Isd_madrid_cash_donation_reduction
> Using Isd_state_tariff_and_tax

# Tests (Coder) — W5-ISD-MD-02

```catala
#[test]
declaration scope CashReductionZeroAndNegative:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope CashReductionZeroAndNegative:
  definition result.donation_amount equals -$1.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction = -$1.00
  assertion result.cash_donation_reduction_applies = true
```

```catala
#[test]
declaration scope CashReductionCumulativeCap:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope CashReductionCumulativeCap:
  definition result.donation_amount equals $10,000.01
  definition result.relationship_group equals GroupII
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $249,999.99
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction = $0.01
```

```catala
#[test]
declaration scope CashReductionPublicDeedUsesAllThreeYearDonations:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope CashReductionPublicDeedUsesAllThreeYearDonations:
  definition result.donation_amount equals $6,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $5,000.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction_applies = false
  assertion result.cash_donation_reduction = $0.00
```

```catala
#[test]
declaration scope CashReductionThresholdCap:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope CashReductionThresholdCap:
  definition result.donation_amount equals $250,000.01
  definition result.relationship_group equals GroupIII
  definition result.donee_is_second_degree_collateral_by_consanguinity equals true
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction = $250,000.00
```

```catala
#[test]
declaration scope CashThreshold_9_999_99:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope CashThreshold_9_999_99:
  definition result.donation_amount equals $9,999.99
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction >= $0.00
```

```catala
#[test]
declaration scope CashThreshold_10_000_00:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope CashThreshold_10_000_00:
  definition result.donation_amount equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction >= $0.00
```

```catala
#[test]
declaration scope CashThreshold_10_000_01:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope CashThreshold_10_000_01:
  definition result.donation_amount equals $10,000.01
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction >= $0.00
```

```catala
#[test]
declaration scope CashThreshold_249_999_99:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope CashThreshold_249_999_99:
  definition result.donation_amount equals $249,999.99
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction >= $0.00
```

```catala
#[test]
declaration scope CashThreshold_250_000_00:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope CashThreshold_250_000_00:
  definition result.donation_amount equals $250,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction >= $0.00
```

```catala
#[test]
declaration scope CashThreshold_250_000_01:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope CashThreshold_250_000_01:
  definition result.donation_amount equals $250,000.01
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction >= $0.00
```
