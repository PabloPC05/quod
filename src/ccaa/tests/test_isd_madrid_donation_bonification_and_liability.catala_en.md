> Using Isd_madrid_donation_bonification_and_liability
> Using Isd_state_tariff_and_tax

# Tests (Coder) — W5-ISD-MD-05

```catala
#[test]
declaration scope SmallDonation100Percent:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope SmallDonation100Percent:
  definition result.taxable_base equals $1,000.00
  definition result.tax_liability_before_bonification equals $1,000.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_rate = 100%
  assertion result.bonification_amount = $1,000.00
  assertion result.self_assessment_exempt = true
```

```catala
#[test]
declaration scope GroupI99Percent:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope GroupI99Percent:
  definition result.taxable_base equals $1,000.01
  definition result.tax_liability_before_bonification equals $1,000.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_rate = 99%
  assertion result.bonification_amount = $990.00
```

```catala
#[test]
declaration scope GroupIII50Percent:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope GroupIII50Percent:
  definition result.taxable_base equals $1,000.01
  definition result.tax_liability_before_bonification equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_rate = 50%
  assertion result.bonification_amount = $500.00
```

```catala
#[test]
declaration scope GroupIVNoBonification:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope GroupIVNoBonification:
  definition result.taxable_base equals $1,000.01
  definition result.tax_liability_before_bonification equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_rate = 0%
  assertion result.bonification_amount = $0.00
```

```catala
#[test]
declaration scope UnjustifiedCashDisallowsBonification:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope UnjustifiedCashDisallowsBonification:
  definition result.taxable_base equals $1,000.01
  definition result.tax_liability_before_bonification equals $1,000.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals true
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_rate = 0%
  assertion result.bonification_amount = $0.00
```

```catala
#[test]
declaration scope BonificationThreshold_0_00:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope BonificationThreshold_0_00:
  definition result.taxable_base equals $0.00
  definition result.tax_liability_before_bonification equals $100.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_amount >= $0.00
```

```catala
#[test]
declaration scope BonificationThreshold_0_01:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope BonificationThreshold_0_01:
  definition result.taxable_base equals $0.01
  definition result.tax_liability_before_bonification equals $100.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_amount >= $0.00
```

```catala
#[test]
declaration scope BonificationThreshold_999_99:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope BonificationThreshold_999_99:
  definition result.taxable_base equals $999.99
  definition result.tax_liability_before_bonification equals $100.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_amount >= $0.00
```

```catala
#[test]
declaration scope BonificationThreshold_1_000_00:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope BonificationThreshold_1_000_00:
  definition result.taxable_base equals $1,000.00
  definition result.tax_liability_before_bonification equals $100.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_amount >= $0.00
```

```catala
#[test]
declaration scope BonificationThreshold_1_000_01:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope BonificationThreshold_1_000_01:
  definition result.taxable_base equals $1,000.01
  definition result.tax_liability_before_bonification equals $100.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_amount >= $0.00
```

```catala
#[test]
declaration scope BonificationThreshold_9_999_99:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope BonificationThreshold_9_999_99:
  definition result.taxable_base equals $9,999.99
  definition result.tax_liability_before_bonification equals $100.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_amount >= $0.00
```

```catala
#[test]
declaration scope BonificationThreshold_10_000_00:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope BonificationThreshold_10_000_00:
  definition result.taxable_base equals $10,000.00
  definition result.tax_liability_before_bonification equals $100.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_amount >= $0.00
```

```catala
#[test]
declaration scope BonificationThreshold_10_000_01:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope BonificationThreshold_10_000_01:
  definition result.taxable_base equals $10,000.01
  definition result.tax_liability_before_bonification equals $100.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals true
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_amount >= $0.00
```

```catala
#[test]
declaration scope BonificationNegativeTax:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope BonificationNegativeTax:
  definition result.taxable_base equals $1,001.00
  definition result.tax_liability_before_bonification equals -$1.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_amount = $0.00
```
```catala
#[test]
declaration scope SmallDonationRuleIsIndependentOfGroupBonificationFormalities:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope SmallDonationRuleIsIndependentOfGroupBonificationFormalities:
  definition result.taxable_base equals $1,000.00
  definition result.tax_liability_before_bonification equals $100.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals true
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_rate = 100%
```

```catala
#[test]
declaration scope ThreeYearAggregateAtSmallDonationLimit:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope ThreeYearAggregateAtSmallDonationLimit:
  definition result.taxable_base equals $1,000.00
  definition result.tax_liability_before_bonification equals $100.00
  definition result.relationship_group equals GroupIV
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_rate = 100%
  assertion result.bonification_amount = $100.00
```

```catala
#[test]
declaration scope ThreeYearAggregateOverSmallDonationLimit:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope ThreeYearAggregateOverSmallDonationLimit:
  definition result.taxable_base equals $1,000.01
  definition result.tax_liability_before_bonification equals $100.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.00
  assertion result.bonification_rate = 99%
  assertion result.bonification_amount = $99.00
```
