> Using Isd_castilla_la_mancha_donation_bonus
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CM-05 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCM5Bracket0Below:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Bracket0Below:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.theoretical_tax_liability equals -$0.01
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.bonus_rate = 95%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCM5Bracket0Exact:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Bracket0Exact:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.bonus_rate = 95%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCM5Bracket0Above:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Bracket0Above:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 95%
  assertion result.regional_bonus_amount = $95.00
  assertion result.net_tax = $5.00
```

```catala
#[test]
declaration scope CoderCM5Bracket120000Below:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Bracket120000Below:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $119,999.99
  definition result.theoretical_taxable_base equals $119,999.99
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 95%
  assertion result.regional_bonus_amount = $95.00
  assertion result.net_tax = $5.00
```

```catala
#[test]
declaration scope CoderCM5Bracket120000Exact:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Bracket120000Exact:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $120,000.00
  definition result.theoretical_taxable_base equals $120,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 90%
  assertion result.regional_bonus_amount = $90.00
  assertion result.net_tax = $10.00
```

```catala
#[test]
declaration scope CoderCM5Bracket120000Above:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Bracket120000Above:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $120,000.01
  definition result.theoretical_taxable_base equals $120,000.01
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 90%
  assertion result.regional_bonus_amount = $90.00
  assertion result.net_tax = $10.00
```

```catala
#[test]
declaration scope CoderCM5Bracket240000Below:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Bracket240000Below:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $239,999.99
  definition result.theoretical_taxable_base equals $239,999.99
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 90%
  assertion result.regional_bonus_amount = $90.00
  assertion result.net_tax = $10.00
```

```catala
#[test]
declaration scope CoderCM5Bracket240000Exact:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Bracket240000Exact:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $240,000.00
  definition result.theoretical_taxable_base equals $240,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $85.00
  assertion result.net_tax = $15.00
```

```catala
#[test]
declaration scope CoderCM5Bracket240000Above:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Bracket240000Above:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $240,000.01
  definition result.theoretical_taxable_base equals $240,000.01
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $85.00
  assertion result.net_tax = $15.00
```

```catala
#[test]
declaration scope CoderCM5Partner0:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Partner0:
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals true
  definition result.partnership_in_public_document equals true
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCM5Partner1:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Partner1:
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 1
  definition result.registered_partner equals true
  definition result.partnership_in_public_document equals true
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCM5Partner2:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Partner2:
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 2
  definition result.registered_partner equals true
  definition result.partnership_in_public_document equals true
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $85.00
  assertion result.net_tax = $15.00
```

```catala
#[test]
declaration scope CoderCM5Partner3:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Partner3:
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 3
  definition result.registered_partner equals true
  definition result.partnership_in_public_document equals true
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $85.00
  assertion result.net_tax = $15.00
```

```catala
#[test]
declaration scope CoderCM5NoInstrument:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5NoInstrument:
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 2
  definition result.registered_partner equals true
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCM5Foster:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Foster:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals true
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $85.00
  assertion result.net_tax = $15.00
```

```catala
#[test]
declaration scope CoderCM5ProtectedOnly:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5ProtectedOnly:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals Between33And65
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.5
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $47.50
  assertion result.net_tax = $52.50
```

```catala
#[test]
declaration scope CoderCM5BothCauses:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5BothCauses:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 1.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $99.25
  assertion result.net_tax = $0.75
```

```catala
#[test]
declaration scope CoderCM5ProtectedAll:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5ProtectedAll:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 1.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $95.00
  assertion result.net_tax = $5.00
```

```catala
#[test]
declaration scope CoderCM5Exhausted:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Exhausted:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $101.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCM5Prorated:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Prorated:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $600,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $10.00
  assertion result.tax_liability = $50.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $34.00
  assertion result.net_tax = $6.00
```

```catala
#[test]
declaration scope CoderCM5CurrentBracket:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5CurrentBracket:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $25.00
  assertion result.bonus_rate = 95%
  assertion result.regional_bonus_amount = $23.75
  assertion result.net_tax = $1.25
```

```catala
#[test]
declaration scope CoderCM5NoPublic_Deed:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5NoPublic_Deed:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals false
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCM5NoOrigin_And_Location_Stated:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5NoOrigin_And_Location_Stated:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals false
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCM5NoCash_Or_Equivalent:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5NoCash_Or_Equivalent:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals false
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCM5Sold:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Sold:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals false
  definition result.fiscal_identification_complete equals true
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCM5Retained:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5Retained:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals false
  definition result.fiscal_identification_complete equals true
  definition result.retention_met equals true
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $85.00
  assertion result.net_tax = $15.00
```

```catala
#[test]
declaration scope CoderCM5ExemptBusiness:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5ExemptBusiness:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals false
  definition result.fiscal_identification_complete equals true
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $85.00
  assertion result.net_tax = $15.00
```

```catala
#[test]
declaration scope CoderCM5HalfCent:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope CoderCM5HalfCent:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $600,000.00
  definition result.theoretical_tax_liability equals $0.01
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```
