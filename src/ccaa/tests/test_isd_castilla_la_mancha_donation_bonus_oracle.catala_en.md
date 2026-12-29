> Using Isd_castilla_la_mancha_donation_bonus
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CM-05 · Oracle · 17 bis, 18

```catala
#[test]
declaration scope Test_Isd_CM05_Below120000_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Below120000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $119,999.99
  definition result.theoretical_taxable_base equals $119,999.99
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_At120000_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_At120000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $120,000.00
  definition result.theoretical_taxable_base equals $120,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_Above120000_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Above120000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $120,000.01
  definition result.theoretical_taxable_base equals $120,000.01
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_Below240000_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Below240000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $239,999.99
  definition result.theoretical_taxable_base equals $239,999.99
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_At240000_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_At240000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $240,000.00
  definition result.theoretical_taxable_base equals $240,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.85
  assertion result.regional_bonus_amount = $850.00
  assertion result.net_tax = $150.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_Above240000_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Above240000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $240,000.01
  definition result.theoretical_taxable_base equals $240,000.01
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.85
  assertion result.regional_bonus_amount = $850.00
  assertion result.net_tax = $150.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_GroupI_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_GroupI_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_Empty_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Empty_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.theoretical_tax_liability equals $0.00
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
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_OneCent_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_OneCent_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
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
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_HalfBase_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_HalfBase_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $500.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $360.00
  assertion result.net_tax = $40.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_Exhausted_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Exhausted_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  definition result.prior_deductions equals $1,100.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_NegativeDeduction_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_NegativeDeduction_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  definition result.prior_deductions equals -$0.01
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_DisabilityAndProtection_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_DisabilityAndProtection_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $995.00
  assertion result.net_tax = $5.00
```

0,06 × (0,90 + 0,10 × 0,5 × 0,95) = 0,05685.

```catala
#[test]
declaration scope Test_Isd_CM05_SingleRounding_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_SingleRounding_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $0.06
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
  assertion result.tax_liability = $0.06
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $0.06
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_HalfProtected_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_HalfProtected_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $947.50
  assertion result.net_tax = $52.50
```

```catala
#[test]
declaration scope Test_Isd_CM05_DisabilityOnly_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_DisabilityOnly_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_Below65_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Below65_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_WholeProtected_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_WholeProtected_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_AlmostWholeProtected_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_AlmostWholeProtected_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.99
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $940.50
  assertion result.net_tax = $59.50
```

```catala
#[test]
declaration scope Test_Isd_CM05_Foster_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Foster_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_Partner0_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Partner0_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_Partner1_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Partner1_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_Partner2_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Partner2_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_Partner3_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Partner3_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_NoProof_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_NoProof_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_NoRegistration_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_NoRegistration_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 2
  definition result.registered_partner equals false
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_NoDeed_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_NoDeed_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_OriginMissing_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_OriginMissing_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 1.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals false
  definition result.cash_or_equivalent equals true
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals false
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_MissingId_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_MissingId_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.public_deed equals true
  definition result.origin_and_location_stated equals true
  definition result.cash_or_equivalent equals false
  definition result.fiscal_identification_complete equals false
  definition result.retention_met equals true
  definition result.exempt_business_meets_article_twenty equals false
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_Sold_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Sold_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_Kept_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_Kept_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM05_ExemptBusiness_Oracle:
  output result scope Isd_castilla_la_mancha_donation_bonus.IsdCastillaLaManchaDonationBonus

scope Test_Isd_CM05_ExemptBusiness_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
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
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```
