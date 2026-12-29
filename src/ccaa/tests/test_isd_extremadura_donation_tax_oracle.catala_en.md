> Using Isd_extremadura_donation_tax
> Using Isd_state_tariff_and_tax

# W8-EX-14 · ISD 2026 · Extremadura · Donaciones · cuota estatal y bonificaciones · Oracle

Art. 30 y ADR 084 §§1 y 3. La base imponible acumulada en tres años determina la escritura. Para la cuota se pondera el 99 % y el 50 % por la longitud ocupada en cada tramo de base liquidable o de valor íntegro a tipo medio. La cuota teórica llega de la tarifa estatal.

```catala
#[test]
declaration scope Test_W8EX14_August4_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_August4_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-04|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-04|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.version_applicable = false
```

```catala
#[test]
declaration scope Test_W8EX14_August5_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_August5_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-05|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-05|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = $3.06
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_August6_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_August6_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-06|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-06|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = $3.06
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Zero_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Zero_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $0.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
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
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Cent_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Cent_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $0.01
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $0.01
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_NegativeBase_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_NegativeBase_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals (-$0.01)
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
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
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_NoCurrentBase_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_NoCurrentBase_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_NoFullValue_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_NoFullValue_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $0.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $4,000.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals true
  definition result.full_acquisition_value equals $0.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $4,000.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Threshold300000Below_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Threshold300000Below_Oracle:
  definition result.reduced_taxable_base equals $299,999.99
  definition result.theoretical_taxable_base equals $299,999.99
  definition result.gross_tax equals $55,466.81
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $55,466.81
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $299,999.99
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $299,999.99
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $55,466.81
  assertion result.regional_bonus_amount = $54,912.14
  assertion result.net_tax = $554.67
  assertion result.tax_payable = $554.67
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Threshold300000Equal_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Threshold300000Equal_Oracle:
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.gross_tax equals $55,466.81
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $55,466.81
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $300,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $300,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $55,466.81
  assertion result.regional_bonus_amount = $54,912.14
  assertion result.net_tax = $554.67
  assertion result.tax_payable = $554.67
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Threshold300000Above_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Threshold300000Above_Oracle:
  definition result.reduced_taxable_base equals $300,000.01
  definition result.theoretical_taxable_base equals $300,000.01
  definition result.gross_tax equals $55,466.81
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $55,466.81
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $300,000.01
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $300,000.01
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $55,466.81
  assertion result.regional_bonus_amount = $54,912.14
  assertion result.net_tax = $554.67
  assertion result.tax_payable = $554.67
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Threshold600000Below_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Threshold600000Below_Oracle:
  definition result.reduced_taxable_base equals $599,999.99
  definition result.theoretical_taxable_base equals $599,999.99
  definition result.gross_tax equals $140,518.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $140,518.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $599,999.99
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $599,999.99
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $140,518.76
  assertion result.regional_bonus_amount = $104,686.48
  assertion result.net_tax = $35,832.28
  assertion result.tax_payable = $35,832.28
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Threshold600000Equal_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Threshold600000Equal_Oracle:
  definition result.reduced_taxable_base equals $600,000.00
  definition result.theoretical_taxable_base equals $600,000.00
  definition result.gross_tax equals $140,518.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $140,518.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $600,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $600,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $140,518.76
  assertion result.regional_bonus_amount = $104,686.48
  assertion result.net_tax = $35,832.28
  assertion result.tax_payable = $35,832.28
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Threshold600000Above_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Threshold600000Above_Oracle:
  definition result.reduced_taxable_base equals $600,000.01
  definition result.theoretical_taxable_base equals $600,000.01
  definition result.gross_tax equals $140,518.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $140,518.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $600,000.01
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $600,000.01
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $140,518.76
  assertion result.regional_bonus_amount = $104,686.47
  assertion result.net_tax = $35,832.29
  assertion result.tax_payable = $35,832.29
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Threshold450000Below_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Threshold450000Below_Oracle:
  definition result.reduced_taxable_base equals $449,999.99
  definition result.theoretical_taxable_base equals $449,999.99
  definition result.gross_tax equals $95,893.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $95,893.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $449,999.99
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $449,999.99
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $95,893.76
  assertion result.regional_bonus_amount = $94,934.82
  assertion result.net_tax = $958.94
  assertion result.tax_payable = $958.94
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Threshold450000Equal_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Threshold450000Equal_Oracle:
  definition result.reduced_taxable_base equals $450,000.00
  definition result.theoretical_taxable_base equals $450,000.00
  definition result.gross_tax equals $95,893.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $95,893.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $450,000.00
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $450,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $95,893.76
  assertion result.regional_bonus_amount = $94,934.82
  assertion result.net_tax = $958.94
  assertion result.tax_payable = $958.94
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Threshold450000Above_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Threshold450000Above_Oracle:
  definition result.reduced_taxable_base equals $450,000.01
  definition result.theoretical_taxable_base equals $450,000.01
  definition result.gross_tax equals $95,893.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $95,893.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $450,000.01
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $450,000.01
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $95,893.76
  assertion result.regional_bonus_amount = $94,934.82
  assertion result.net_tax = $958.94
  assertion result.tax_payable = $958.94
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Threshold750000Below_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Threshold750000Below_Oracle:
  definition result.reduced_taxable_base equals $749,999.99
  definition result.theoretical_taxable_base equals $749,999.99
  definition result.gross_tax equals $185,143.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $185,143.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $749,999.99
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $749,999.99
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $185,143.76
  assertion result.regional_bonus_amount = $147,004.15
  assertion result.net_tax = $38,139.61
  assertion result.tax_payable = $38,139.61
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Threshold750000Equal_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Threshold750000Equal_Oracle:
  definition result.reduced_taxable_base equals $750,000.00
  definition result.theoretical_taxable_base equals $750,000.00
  definition result.gross_tax equals $185,143.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $185,143.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $750,000.00
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $750,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $185,143.76
  assertion result.regional_bonus_amount = $147,004.15
  assertion result.net_tax = $38,139.61
  assertion result.tax_payable = $38,139.61
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Threshold750000Above_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Threshold750000Above_Oracle:
  definition result.reduced_taxable_base equals $750,000.01
  definition result.theoretical_taxable_base equals $750,000.01
  definition result.gross_tax equals $185,143.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $185,143.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $750,000.01
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $750,000.01
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $185,143.76
  assertion result.regional_bonus_amount = $147,004.14
  assertion result.net_tax = $38,139.62
  assertion result.tax_payable = $38,139.62
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_PrivateBelow_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_PrivateBelow_Oracle:
  definition result.reduced_taxable_base equals $9,999.99
  definition result.theoretical_taxable_base equals $9,999.99
  definition result.gross_tax equals $782.06
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $782.06
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $9,999.99
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $9,999.99
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $782.06
  assertion result.regional_bonus_amount = $774.24
  assertion result.net_tax = $7.82
  assertion result.tax_payable = $7.82
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_PrivateEqual_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_PrivateEqual_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $782.06
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $782.06
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $10,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $10,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $782.06
  assertion result.regional_bonus_amount = $774.24
  assertion result.net_tax = $7.82
  assertion result.tax_payable = $7.82
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_PrivateAbove_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_PrivateAbove_Oracle:
  definition result.reduced_taxable_base equals $10,000.01
  definition result.theoretical_taxable_base equals $10,000.01
  definition result.gross_tax equals $782.06
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $782.06
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $10,000.01
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $10,000.01
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $782.06
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $782.06
  assertion result.tax_payable = $782.06
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Insurance_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Insurance_Oracle:
  definition result.reduced_taxable_base equals $10,000.01
  definition result.theoretical_taxable_base equals $10,000.01
  definition result.gross_tax equals $782.06
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $782.06
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $10,000.01
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals true
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $10,000.01
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $782.06
  assertion result.regional_bonus_amount = $774.24
  assertion result.net_tax = $7.82
  assertion result.tax_payable = $7.82
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_ImposableNotReduced_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_ImposableNotReduced_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $10,000.01
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $10,000.01
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
  assertion result.tax_payable = $306.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_PriorImposableBelow_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_PriorImposableBelow_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $5,999.99
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = $3.06
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_PriorImposableEqual_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_PriorImposableEqual_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $6,000.00
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = $3.06
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_PriorImposableAbove_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_PriorImposableAbove_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $6,000.01
  definition result.public_document equals false
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
  assertion result.tax_payable = $306.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_FundsSameDay_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_FundsSameDay_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = $3.06
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_FundsBefore_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_FundsBefore_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-29|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = $3.06
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_FundsDue_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_FundsDue_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = $3.06
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_FundsLate_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_FundsLate_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-10-01|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
  assertion result.tax_payable = $306.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_FundsMissing_payment_valid_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_FundsMissing_payment_valid_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals true
  definition result.payment_valid equals false
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
  assertion result.tax_payable = $306.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_FundsMissing_bank_receipt_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_FundsMissing_bank_receipt_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals false
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
  assertion result.tax_payable = $306.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_FundsMissing_funds_origin_recorded_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_FundsMissing_funds_origin_recorded_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals false
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
  assertion result.tax_payable = $306.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_FundsMissing_financial_origin_proven_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_FundsMissing_financial_origin_proven_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals true
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals false
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
  assertion result.tax_payable = $306.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_LateReturn_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_LateReturn_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals false
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
  assertion result.tax_payable = $306.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Farm_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Farm_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $400,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $400,000.00
  definition result.farm_reduction_exact equals 396000.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
  assertion result.tax_payable = $306.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_GroupI_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_GroupI_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupI
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = $3.06
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_GroupIV_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_GroupIV_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.theoretical_liability equals $612.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $612.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $612.00
  assertion result.tax_payable = $612.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_Partner_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_Partner_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.theoretical_liability equals $612.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals true
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $612.00
  assertion result.regional_bonus_amount = $605.88
  assertion result.net_tax = $6.12
  assertion result.tax_payable = $6.12
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_NoBalance_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_NoBalance_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $306.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_DeductionAndRefund_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_DeductionAndRefund_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $1.00
  definition result.payments_on_account equals $2.07
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $2.06
  assertion result.tax_payable = (-$0.01)
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_NetFloor_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_NetFloor_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $4.00
  definition result.payments_on_account equals $1.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $4,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals false
  definition result.full_acquisition_value equals $4,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $0.00
  assertion result.tax_payable = (-$1.00)
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_PriorFullNotImposable_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_PriorFullNotImposable_Oracle:
  # Los 200 000 íntegros previos desplazan el inicio del tramo. Cuota actual de 81 018,76 / 4 y bonificación del 74,5 %.
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.gross_tax equals $81,018.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $81,018.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $100,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $100,000.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals true
  definition result.full_acquisition_value equals $200,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $200,000.00
  assertion result.tax_liability = $20,254.69
  assertion result.regional_bonus_amount = $15,089.74
  assertion result.net_tax = $5,164.95
  assertion result.tax_payable = $5,164.95
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_CrossFirst_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_CrossFirst_Oracle:
  # 100 000 al 99 % y otros 100 000 al 50 % dan el 74,5 %.
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.gross_tax equals $81,018.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $81,018.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $200,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $200,000.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals true
  definition result.full_acquisition_value equals $200,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $200,000.00
  assertion result.tax_liability = $40,509.38
  assertion result.regional_bonus_amount = $30,179.49
  assertion result.net_tax = $10,329.89
  assertion result.tax_payable = $10,329.89
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_SplitOwnership_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_SplitOwnership_Oracle:
  # Cuota imputada al 50 %. Del valor íntegro, 3/4 al 99 % y 1/4 al 50 %.
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.gross_tax equals $81,018.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $81,018.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $200,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals true
  definition result.full_acquisition_value equals $400,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $40,509.38
  assertion result.regional_bonus_amount = $35,141.89
  assertion result.net_tax = $5,367.49
  assertion result.tax_payable = $5,367.49
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_SplitDisabled_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_SplitDisabled_Oracle:
  # Los 400 000 íntegros están dentro del primer tramo ampliado.
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.gross_tax equals $81,018.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $81,018.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $200,000.00
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $0.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals true
  definition result.full_acquisition_value equals $400,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $0.00
  assertion result.tax_liability = $40,509.38
  assertion result.regional_bonus_amount = $40,104.29
  assertion result.net_tax = $405.09
  assertion result.tax_payable = $405.09
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_CrossSecond_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_CrossSecond_Oracle:
  # Solo 100 000 de 200 000 al 50 %. El saldo es 170 268,76 × 2/7 × 3/4.
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $700,000.00
  definition result.gross_tax equals $170,268.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $170,268.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $200,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $500,000.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals true
  definition result.full_acquisition_value equals $200,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $500,000.00
  assertion result.tax_liability = $48,648.22
  assertion result.regional_bonus_amount = $12,162.05
  assertion result.net_tax = $36,486.16
  assertion result.tax_payable = $36,486.16
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_BeyondSecond_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_BeyondSecond_Oracle:
  # Se han agotado ambos tramos.
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $700,000.00
  definition result.gross_tax equals $170,268.76
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $170,268.76
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $100,000.00
  definition result.disabled equals false
  definition result.prior_same_donor_bases equals $600,000.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals true
  definition result.full_acquisition_value equals $100,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $600,000.00
  assertion result.tax_liability = $24,324.11
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $24,324.11
  assertion result.tax_payable = $24,324.11
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_CrossDisabledSecond_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_CrossDisabledSecond_Oracle:
  # De 700 000 a 750 000 al 50 % y el resto sin bonificación.
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $800,000.00
  definition result.gross_tax equals $200,122.67
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $200,122.67
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $100,000.00
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $700,000.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals true
  definition result.full_acquisition_value equals $100,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $700,000.00
  assertion result.tax_liability = $25,015.33
  assertion result.regional_bonus_amount = $6,253.83
  assertion result.net_tax = $18,761.50
  assertion result.tax_payable = $18,761.50
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX14_BeyondDisabled_Oracle:
  output result scope Isd_extremadura_donation_tax.ExtremaduraIsdDonationTax

scope Test_W8EX14_BeyondDisabled_Oracle:
  # Los antecedentes alcanzan el segundo límite ampliado.
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $800,000.00
  definition result.gross_tax equals $200,122.67
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $200,122.67
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.taxable_base equals $50,000.00
  definition result.disabled equals true
  definition result.prior_same_donor_bases equals $750,000.00
  definition result.public_document equals true
  definition result.insurance equals false
  definition result.financial_gift equals false
  definition result.payment_valid equals true
  definition result.bank_receipt equals true
  definition result.funds_origin_recorded equals true
  definition result.delivery_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.average_rate_applies equals true
  definition result.full_acquisition_value equals $50,000.00
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-08-31|
  definition result.financial_origin_proven equals true
  definition result.prior_full_value equals $750,000.00
  assertion result.tax_liability = $12,507.67
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $12,507.67
  assertion result.tax_payable = $12,507.67
  assertion result.version_applicable = true
```
