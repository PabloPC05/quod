> Using Isd_murcia_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-MU-07 · Pruebas del Coder

```catala
#[test]
declaration scope MU7_BaseNegative0_01:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_BaseNegative0_01:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals -$0.01
  definition result.theoretical_tax_liability equals -$0.01
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope MU7_Base0:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_Base0:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.theoretical_tax_liability equals $0.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope MU7_Base0_01:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_Base0_01:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.theoretical_tax_liability equals $0.01
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.01
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope MU7_GroupI:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_GroupI:
  definition result.relationship_group equals GroupI
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $10.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $23.10
  assertion result.net_tax = $0.23
```

```catala
#[test]
declaration scope MU7_GroupII:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_GroupII:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $10.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $23.10
  assertion result.net_tax = $0.23
```

```catala
#[test]
declaration scope MU7_GroupIII:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_GroupIII:
  definition result.relationship_group equals GroupIII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $10.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $23.10
  assertion result.net_tax = $0.23
```

```catala
#[test]
declaration scope MU7_GroupIV:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_GroupIV:
  definition result.relationship_group equals GroupIV
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $10.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $23.33
```

```catala
#[test]
declaration scope MU7_Exhausted:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_Exhausted:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $34.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope MU7_NegativeDeduction:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_NegativeDeduction:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals -$1.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $33.00
  assertion result.net_tax = $0.33
```

```catala
#[test]
declaration scope MU7_ZeroDivisor:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_ZeroDivisor:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope MU7_FractionalCent:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_FractionalCent:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $2.00
  definition result.theoretical_tax_liability equals $0.01
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.01
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope MU7_LateCorrection:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_LateCorrection:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.public_document_in_time equals false
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $33.33
```

```catala
#[test]
declaration scope MU7_MissingProof:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_MissingProof:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals false
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $33.33
```

```catala
#[test]
declaration scope MU7_MissingOrigin:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_MissingOrigin:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $33.33
```

```catala
#[test]
declaration scope MU7_NonCash:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope MU7_NonCash:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals false
  definition result.origin_proven equals false
  definition result.origin_in_document equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $33.00
  assertion result.net_tax = $0.33
```
