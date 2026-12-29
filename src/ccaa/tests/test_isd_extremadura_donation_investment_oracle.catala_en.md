> Using Isd_extremadura_donation_investment

# W8-EX-09 · ISD 2026 · Extremadura · Donaciones · inversión de colaterales · Oracle

Art. 24. La escritura depende de la donación actual. Se descuenta el historial conjunto de los colaterales antes de aplicar el 99 %. La mayoría de edad a los 18 años o emancipación y la permanencia de cinco años se reciben ya acreditadas.

```catala
#[test]
declaration scope Test_W8EX09_August4_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_August4_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-04|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-04|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-04|
  assertion result.version_applicable = false
```

```catala
#[test]
declaration scope Test_W8EX09_August5_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_August5_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-05|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-05|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-05|
  assertion result.investment_reduction = $99.00
  assertion result.investment_reduction_exact = 99.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_August6_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_August6_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-06|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-06|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-06|
  assertion result.investment_reduction = $99.00
  assertion result.investment_reduction_exact = 99.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_PrivateNegative_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_PrivateNegative_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals (-$0.01)
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_PrivateZero_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_PrivateZero_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $0.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_PrivateCent_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_PrivateCent_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $0.01
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction = $0.01
  assertion result.investment_reduction_exact = 0.0099
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_PrivateBelow_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_PrivateBelow_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $9,999.99
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction = $9,899.99
  assertion result.investment_reduction_exact = 9899.9901
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_PrivateEqual_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_PrivateEqual_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $10,000.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction = $9,900.00
  assertion result.investment_reduction_exact = 9900.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_PrivateAbove_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_PrivateAbove_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $10,000.01
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_OwnGiftOnly_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_OwnGiftOnly_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $10,000.00
  definition result.prior_qualifying_gifts equals $5,000.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction = $9,900.00
  assertion result.investment_reduction_exact = 9900.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_PublicAbove_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_PublicAbove_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $10,000.01
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $9,900.01
  assertion result.investment_reduction_exact = 9900.0099
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_OrdinaryBelow_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_OrdinaryBelow_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $299,999.99
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $296,999.99
  assertion result.investment_reduction_exact = 296999.9901
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_OrdinaryEqual_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_OrdinaryEqual_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $300,000.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $297,000.00
  assertion result.investment_reduction_exact = 297000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_OrdinaryAbove_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_OrdinaryAbove_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $300,000.01
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $297,000.00
  assertion result.investment_reduction_exact = 297000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_OrdinaryOneCentLeft_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_OrdinaryOneCentLeft_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $299,999.99
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.01
  assertion result.investment_reduction_exact = 0.0099
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_OrdinaryExhausted_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_OrdinaryExhausted_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $300,000.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_OrdinaryOverdrawn_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_OrdinaryOverdrawn_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $300,000.01
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_DisabledBelow_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_DisabledBelow_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $449,999.99
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals true
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $445,499.99
  assertion result.investment_reduction_exact = 445499.9901
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_DisabledEqual_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_DisabledEqual_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $450,000.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals true
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $445,500.00
  assertion result.investment_reduction_exact = 445500.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_DisabledAbove_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_DisabledAbove_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $450,000.01
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals true
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $445,500.00
  assertion result.investment_reduction_exact = 445500.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_DisabledOneCentLeft_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_DisabledOneCentLeft_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $449,999.99
  definition result.disabled equals true
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.01
  assertion result.investment_reduction_exact = 0.0099
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_DisabledExhausted_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_DisabledExhausted_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $450,000.00
  definition result.disabled equals true
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_DisabledOverdrawn_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_DisabledOverdrawn_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $450,000.01
  definition result.disabled equals true
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Degree0_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Degree0_Oracle:
  definition result.collateral_degree equals 0
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Degree2_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Degree2_Oracle:
  definition result.collateral_degree equals 2
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $99.00
  assertion result.investment_reduction_exact = 99.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Degree3_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Degree3_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $99.00
  assertion result.investment_reduction_exact = 99.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Degree4_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Degree4_Oracle:
  definition result.collateral_degree equals 4
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_CreationImmediate_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_CreationImmediate_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-08-31|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $99.00
  assertion result.investment_reduction_exact = 99.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_CreationBefore_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_CreationBefore_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-27|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $99.00
  assertion result.investment_reduction_exact = 99.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_CreationDue_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_CreationDue_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $99.00
  assertion result.investment_reduction_exact = 99.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_CreationLate_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_CreationLate_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-03-01|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Missing_adult_or_emancipated_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Missing_adult_or_emancipated_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals false
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Missing_invested_in_full_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Missing_invested_in_full_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals false
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Missing_active_local_business_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Missing_active_local_business_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals false
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Missing_purpose_recorded_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Missing_purpose_recorded_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals false
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Missing_retained_or_death_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Missing_retained_or_death_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Missing_option_valid_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Missing_option_valid_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals false
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Missing_payment_valid_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Missing_payment_valid_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals false
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Missing_entire_investment_declared_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Missing_entire_investment_declared_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.0
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals false
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Holding0_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Holding0_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals true
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.0
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Holding4999_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Holding4999_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals true
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.4999
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Holding5000_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Holding5000_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals true
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $99.00
  assertion result.investment_reduction_exact = 99.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_Holding5001_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_Holding5001_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals true
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5001
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $99.00
  assertion result.investment_reduction_exact = 99.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_IneligibleCompany_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_IneligibleCompany_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals true
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX09_NoDirection_Oracle:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope Test_W8EX09_NoDirection_Oracle:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals true
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2026-09-30|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
  assertion result.version_applicable = true
```
