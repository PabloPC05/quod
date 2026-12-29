> Using Isd_comunitat_valenciana_donation_bonus
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CV-10 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCV10Date0:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Date0:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-05-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCV10Date1:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Date1:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-06-01|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope CoderCV10Date2:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Date2:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-06-02|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope CoderCV10Date3:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Date3:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-10|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope CoderCV10Date4:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Date4:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-11|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope CoderCV10Date5:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Date5:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-12|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope CoderCV10Affinity:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Affinity:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCV10Partial:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Partial:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $50.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $20.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $10.00
  assertion result.net_tax = $70.00
```

```catala
#[test]
declaration scope CoderCV10AfterNotice:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10AfterNotice:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $0.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCV10Exhausted:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Exhausted:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $125.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCV10Severe:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Severe:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
```

```catala
#[test]
declaration scope CoderCV10Moderate:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Moderate:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Between33And65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope CoderCV10Mental:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Mental:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-06-01|
  definition result.taxpayer_disability_level equals Between33And65
  definition result.permanent_mental_disability equals true
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
```

```catala
#[test]
declaration scope CoderCV10Kinship:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Kinship:
  definition result.relationship_group equals GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals true
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
```

```catala
#[test]
declaration scope CoderCV10Overlap:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Overlap:
  definition result.relationship_group equals GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals true
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
```

```catala
#[test]
declaration scope CoderCV10Liability0Below:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Liability0Below:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $0.00
  definition result.reduced_taxable_base equals $0.00
  definition result.tax_liability equals -$0.01
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCV10Liability0Exact:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Liability0Exact:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $0.00
  definition result.reduced_taxable_base equals $0.00
  definition result.tax_liability equals $0.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCV10Liability0Above:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Liability0Above:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $0.01
  definition result.reduced_taxable_base equals $0.01
  definition result.tax_liability equals $0.01
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.01
```

```catala
#[test]
declaration scope CoderCV10Missing:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Missing:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-11|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals false
  definition result.disability_document_met equals false
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCV10LegacyDisability:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10LegacyDisability:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-10|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals false
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
```

```catala
#[test]
declaration scope CoderCV10NoPublicProof:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10NoPublicProof:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-06-01|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals false
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCV10Reformed:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10Reformed:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-11|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
```

```catala
#[test]
declaration scope CoderCV10HalfCent:
  output result scope Isd_comunitat_valenciana_donation_bonus.IsdComunitatValencianaDonationBonus

scope CoderCV10HalfCent:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $1.00
  definition result.reduced_taxable_base equals $1.00
  definition result.tax_liability equals $0.02
  definition result.listed_relative equals false
  definition result.bonus_document_met equals true
  definition result.disability_document_met equals true
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.02
```
