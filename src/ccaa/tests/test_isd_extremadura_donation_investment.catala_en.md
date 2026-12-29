> Using Isd_extremadura_donation_investment

# W8-EX-09 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentBeforeReform:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentBeforeReform:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-04|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentFromReform:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentFromReform:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-05|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 99.0
  assertion result.investment_reduction = $99.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentAfterReform:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentAfterReform:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-06|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 99.0
  assertion result.investment_reduction = $99.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentDegree0:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentDegree0:
  definition result.collateral_degree equals 0
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentDegree2:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentDegree2:
  definition result.collateral_degree equals 2
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 99.0
  assertion result.investment_reduction = $99.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentDegree3:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentDegree3:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 99.0
  assertion result.investment_reduction = $99.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentDegree4:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentDegree4:
  definition result.collateral_degree equals 4
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCashBelow:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCashBelow:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals -$0.01
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCashAt:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCashAt:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCashAbove:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCashAbove:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0099
  assertion result.investment_reduction = $0.01
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCashBelowDeed:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCashBelowDeed:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 9899.9901
  assertion result.investment_reduction = $9,899.99
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCashAtDeed:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCashAtDeed:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 9900.00
  assertion result.investment_reduction = $9,900.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCashAboveDeed:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCashAboveDeed:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCreationBefore:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCreationBefore:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-27|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 99.0
  assertion result.investment_reduction = $99.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCreationAt:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCreationAt:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 99.0
  assertion result.investment_reduction = $99.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCreationLate:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCreationLate:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-03-01|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentSharesZero:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentSharesZero:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals true
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.0
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentSharesBelow:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentSharesBelow:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals true
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.4999
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentSharesAt:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentSharesAt:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals true
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 99.0
  assertion result.investment_reduction = $99.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentSharesAbove:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentSharesAbove:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals true
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5001
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 99.0
  assertion result.investment_reduction = $99.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentNoDirection:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentNoDirection:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals true
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals false
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCompany:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCompany:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals true
  definition result.eligible_company equals false
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentDeniedAdultOrEmancipated:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentDeniedAdultOrEmancipated:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals false
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentDeniedInvestedInFull:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentDeniedInvestedInFull:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals false
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentDeniedActiveLocalBusiness:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentDeniedActiveLocalBusiness:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals false
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentDeniedPurposeRecorded:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentDeniedPurposeRecorded:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals false
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentDeniedEntireInvestmentDeclared:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentDeniedEntireInvestmentDeclared:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals false
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentDeniedRetainedOrDeath:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentDeniedRetainedOrDeath:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentDeniedOptionValid:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentDeniedOptionValid:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals false
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentDeniedPaymentValid:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentDeniedPaymentValid:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $100.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals false
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals false
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Absent
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCap300000Zero:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCap300000Zero:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $0.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals false
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction_exact = 0.00
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCap300000Below:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCap300000Below:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction_exact = 296999.9901
  assertion result.investment_reduction = $296,999.99
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCap300000At:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCap300000At:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction_exact = 297000.00
  assertion result.investment_reduction = $297,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCap300000Above:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCap300000Above:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction_exact = 297000.00
  assertion result.investment_reduction = $297,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentPrior300000:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentPrior300000:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction_exact = 0.0099
  assertion result.investment_reduction = $0.01
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCap450000Zero:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCap450000Zero:
  definition result.collateral_degree equals 3
  definition result.adult_or_emancipated equals true
  definition result.gift_amount equals $0.00
  definition result.prior_qualifying_gifts equals $0.00
  definition result.disabled equals true
  definition result.invested_in_full equals true
  definition result.active_local_business equals true
  definition result.purpose_recorded equals true
  definition result.public_deed equals true
  definition result.shares_acquired equals false
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction_exact = 0.00
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCap450000Below:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCap450000Below:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction_exact = 445499.9901
  assertion result.investment_reduction = $445,499.99
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCap450000At:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCap450000At:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction_exact = 445500.00
  assertion result.investment_reduction = $445,500.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentCap450000Above:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentCap450000Above:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction_exact = 445500.00
  assertion result.investment_reduction = $445,500.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentPrior450000:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentPrior450000:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction_exact = 0.0099
  assertion result.investment_reduction = $0.01
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationInvestmentExhausted:
  output result scope Isd_extremadura_donation_investment.ExtremaduraIsdDonationInvestment

scope TestExtremaduraIsdDonationInvestmentExhausted:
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
  definition result.eligible_company equals true
  definition result.share_fraction equals 0.5
  definition result.director equals true
  definition result.donation_date equals |2026-08-31|
  definition result.creation_date equals |2027-02-28|
  definition result.retained_or_death equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.entire_investment_declared equals true
  definition result.public_deed_date equals Present content |2026-08-31|
  assertion result.investment_reduction_exact = 0.0
  assertion result.investment_reduction = $0.00
  assertion result.version_applicable = true
```
