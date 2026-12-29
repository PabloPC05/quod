> Using Isd_murcia_donation_cash
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-MU-03 · Pruebas del Coder

```catala
#[test]
declaration scope MU3_GiftNegative0_01:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_GiftNegative0_01:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals -$0.01
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals -$0.01
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope MU3_Gift0:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Gift0:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $0.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $0.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope MU3_Gift0_01:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Gift0_01:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $0.01
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $0.01
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.01
  assertion result.adaptation_reduction = $0.01
```

```catala
#[test]
declaration scope MU3_Limit300000At0:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit300000At0:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $0.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit300000At299999_99:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit300000At299999_99:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $299,999.99
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $296,999.99
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit300000At300000:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit300000At300000:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $300,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $297,000.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit300000At300000_01:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit300000At300000_01:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $300,000.01
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $297,000.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit450000At0:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit450000At0:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals Between33And65
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $0.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit450000At449999_99:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit450000At449999_99:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals Between33And65
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $449,999.99
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $445,499.99
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit450000At450000:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit450000At450000:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals Between33And65
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $450,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $445,500.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit450000At450000_01:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit450000At450000_01:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals Between33And65
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $450,000.01
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $445,500.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit10000At0:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit10000At0:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $0.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope MU3_Limit10000At9999_99:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit10000At9999_99:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $9,999.99
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $9,899.99
```

```catala
#[test]
declaration scope MU3_Limit10000At10000:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit10000At10000:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $10,000.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $9,900.00
```

```catala
#[test]
declaration scope MU3_Limit10000At10000_01:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit10000At10000_01:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $10,000.01
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $9,900.00
```

```catala
#[test]
declaration scope MU3_Limit500000At0:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit500000At0:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit500000At499999_99:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit500000At499999_99:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $499,999.99
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit500000At500000:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit500000At500000:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $500,000.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit500000At500000_01:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit500000At500000_01:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $500,000.01
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope MU3_Limit3000000At0:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit3000000At0:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals true
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit3000000At2999999_99:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit3000000At2999999_99:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals true
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $2,999,999.99
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit3000000At3000000:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit3000000At3000000:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals true
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit3000000At3000000_01:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit3000000At3000000_01:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals true
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $3,000,000.01
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit1000000At0:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit1000000At0:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals true
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit1000000At999999_99:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit1000000At999999_99:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals true
  definition result.turnover equals $999,999.99
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit1000000At1000000:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit1000000At1000000:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals true
  definition result.turnover equals $1,000,000.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Limit1000000At1000000_01:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Limit1000000At1000000_01:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals true
  definition result.turnover equals $1,000,000.01
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_EarlierGifts:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_EarlierGifts:
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $299,990.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $9,980.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $9.90
  assertion result.adaptation_reduction = $19.80
```

```catala
#[test]
declaration scope MU3_Exhausted:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Exhausted:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $450,001.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $10,000.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope MU3_ImmediateFamily:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_ImmediateFamily:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope MU3_Constitution:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Constitution:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $3,000,001.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Missing_business_purpose_documented:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Missing_business_purpose_documented:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals false
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Missing_adaptation_deed_met:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Missing_adaptation_deed_met:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals false
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope MU3_Missing_regional_business:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Missing_regional_business:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals false
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Missing_regional_adaptation:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Missing_regional_adaptation:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals false
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope MU3_Missing_operating_business:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Missing_operating_business:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals false
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Missing_investment_within_six_months:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Missing_investment_within_six_months:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals false
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Missing_investment_retention_met:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Missing_investment_retention_met:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals false
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope MU3_Missing_adaptation_within_six_months:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Missing_adaptation_within_six_months:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals false
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope MU3_Missing_required_expenses_invoiced:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope MU3_Missing_required_expenses_invoiced:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals false
  assertion result.business_cash_reduction = $99.00
  assertion result.adaptation_reduction = $0.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_MU3_TwoAcquisitions:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Reject_MU3_TwoAcquisitions:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $100.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals true
  definition result.acquires_professional_practice equals true
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
```
