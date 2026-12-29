> Using Isd_extremadura_donation_tax
> Using Isd_state_tariff_and_tax

# W8-EX-14 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxOrdinary:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxOrdinary:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxCurrentBelow:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxCurrentBelow:
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxCurrentAt:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxCurrentAt:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxCurrentAbove:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxCurrentAbove:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxZeroDivisor:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxZeroDivisor:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxNetFloor:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxNetFloor:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $101.00
  definition result.state_deductions equals $20.00
  definition result.payments_on_account equals $10.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$10.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxAvailable:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxAvailable:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $5.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $95.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxDeductions:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxDeductions:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.25
  definition result.payments_on_account equals $1.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $0.75
  assertion result.tax_payable = -$0.25
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxProrated:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxProrated:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $3,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $33.33
  assertion result.regional_bonus_amount = $33.00
  assertion result.net_tax = $0.33
  assertion result.tax_payable = $0.33
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxNoIntermediateRounding:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxNoIntermediateRounding:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $2,000.00
  definition result.gross_tax equals $0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $0.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxLate:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxLate:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals false
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxThirdGroup:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxThirdGroup:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxPartner:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxPartner:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals true
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxAugust4:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxAugust4:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-04|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxAugust5:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxAugust5:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-05|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxAugust6:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxAugust6:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-06|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBand300000Below:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBand300000Below:
  definition result.reduced_taxable_base equals $299,999.99
  definition result.theoretical_taxable_base equals $299,999.99
  definition result.gross_tax equals $299,999.99
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $299,999.99
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $299,999.99
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $299,999.99
  assertion result.regional_bonus_amount = $296,999.99
  assertion result.net_tax = $3,000.00
  assertion result.tax_payable = $3,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBand300000At:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBand300000At:
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.gross_tax equals $300,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $300,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $300,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $300,000.00
  assertion result.regional_bonus_amount = $297,000.00
  assertion result.net_tax = $3,000.00
  assertion result.tax_payable = $3,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBand300000Above:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBand300000Above:
  definition result.reduced_taxable_base equals $300,000.01
  definition result.theoretical_taxable_base equals $300,000.01
  definition result.gross_tax equals $300,000.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $300,000.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $300,000.01
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $300,000.01
  assertion result.regional_bonus_amount = $297,000.01
  assertion result.net_tax = $3,000.01
  assertion result.tax_payable = $3,000.01
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBand600000Below:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBand600000Below:
  definition result.reduced_taxable_base equals $599,999.99
  definition result.theoretical_taxable_base equals $599,999.99
  definition result.gross_tax equals $599,999.99
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $599,999.99
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $599,999.99
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $599,999.99
  assertion result.regional_bonus_amount = $447,000.00
  assertion result.net_tax = $153,000.00
  assertion result.tax_payable = $153,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBand600000At:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBand600000At:
  definition result.reduced_taxable_base equals $600,000.00
  definition result.theoretical_taxable_base equals $600,000.00
  definition result.gross_tax equals $600,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $600,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $600,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $600,000.00
  assertion result.regional_bonus_amount = $447,000.00
  assertion result.net_tax = $153,000.00
  assertion result.tax_payable = $153,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBand600000Above:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBand600000Above:
  definition result.reduced_taxable_base equals $600,000.01
  definition result.theoretical_taxable_base equals $600,000.01
  definition result.gross_tax equals $600,000.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $600,000.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $600,000.01
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $600,000.01
  assertion result.regional_bonus_amount = $447,000.00
  assertion result.net_tax = $153,000.01
  assertion result.tax_payable = $153,000.01
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBand450000Below:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBand450000Below:
  definition result.reduced_taxable_base equals $449,999.99
  definition result.theoretical_taxable_base equals $449,999.99
  definition result.gross_tax equals $449,999.99
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $449,999.99
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $449,999.99
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $449,999.99
  assertion result.regional_bonus_amount = $445,499.99
  assertion result.net_tax = $4,500.00
  assertion result.tax_payable = $4,500.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBand450000At:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBand450000At:
  definition result.reduced_taxable_base equals $450,000.00
  definition result.theoretical_taxable_base equals $450,000.00
  definition result.gross_tax equals $450,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $450,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $450,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $450,000.00
  assertion result.regional_bonus_amount = $445,500.00
  assertion result.net_tax = $4,500.00
  assertion result.tax_payable = $4,500.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBand450000Above:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBand450000Above:
  definition result.reduced_taxable_base equals $450,000.01
  definition result.theoretical_taxable_base equals $450,000.01
  definition result.gross_tax equals $450,000.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $450,000.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $450,000.01
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $450,000.01
  assertion result.regional_bonus_amount = $445,500.01
  assertion result.net_tax = $4,500.01
  assertion result.tax_payable = $4,500.01
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBand750000Below:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBand750000Below:
  definition result.reduced_taxable_base equals $749,999.99
  definition result.theoretical_taxable_base equals $749,999.99
  definition result.gross_tax equals $749,999.99
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $749,999.99
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $749,999.99
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $749,999.99
  assertion result.regional_bonus_amount = $595,500.00
  assertion result.net_tax = $154,500.00
  assertion result.tax_payable = $154,500.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBand750000At:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBand750000At:
  definition result.reduced_taxable_base equals $750,000.00
  definition result.theoretical_taxable_base equals $750,000.00
  definition result.gross_tax equals $750,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $750,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $750,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $750,000.00
  assertion result.regional_bonus_amount = $595,500.00
  assertion result.net_tax = $154,500.00
  assertion result.tax_payable = $154,500.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBand750000Above:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBand750000Above:
  definition result.reduced_taxable_base equals $750,000.01
  definition result.theoretical_taxable_base equals $750,000.01
  definition result.gross_tax equals $750,000.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $750,000.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $750,000.01
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $750,000.01
  assertion result.regional_bonus_amount = $595,500.00
  assertion result.net_tax = $154,500.01
  assertion result.tax_payable = $154,500.01
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxDocumentZero:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxDocumentZero:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $0.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxDocumentBelow:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxDocumentBelow:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $9,999.99
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxDocumentAt:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxDocumentAt:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $10,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxDocumentAbove:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxDocumentAbove:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $10,000.01
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxPriorDocument:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxPriorDocument:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $9,000.01
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxInsured:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxInsured:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $12,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals true
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxFullValue:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxFullValue:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals true
  definition result.full_acquisition_value equals $2,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $299,000.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $74.50
  assertion result.net_tax = $25.50
  assertion result.tax_payable = $25.50
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxFullValueExcess:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxFullValueExcess:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals true
  definition result.full_acquisition_value equals $2,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $599,000.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
  assertion result.tax_payable = $75.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxNoValue:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxNoValue:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals true
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxPrevious:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxPrevious:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $299,500.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $74.50
  assertion result.net_tax = $25.50
  assertion result.tax_payable = $25.50
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBeyondBands:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBeyondBands:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $600,000.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxIncompatibleFarm:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxIncompatibleFarm:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.001
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBankBefore:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBankBefore:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-29|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBankAt:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBankAt:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBankLate:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBankLate:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-10-01|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxBankPremature:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxBankPremature:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxMissingBankReceipt:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxMissingBankReceipt:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals true
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxMissingFundsOriginRecorded:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxMissingFundsOriginRecorded:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals true
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxMissingFinancialOriginProven:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxMissingFinancialOriginProven:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals true
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationTaxMissingPaymentValid:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope TestExtremaduraIsdDonationTaxMissingPaymentValid:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals true
  definition result.financial_gift equals true
  definition result.payment_valid equals false
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.version_applicable = true
```
