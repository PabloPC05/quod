> Using Isd_castilla_la_mancha_inheritance_bonus
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CM-04 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCM4Bracket0Below:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket0Below:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.bonus_rate = 100%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCM4Bracket0Exact:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket0Exact:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.bonus_rate = 100%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCM4Bracket0Above:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket0Above:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 100%
  assertion result.regional_bonus_amount = $100.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCM4Bracket175000Below:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket175000Below:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $174,999.99
  definition result.theoretical_taxable_base equals $174,999.99
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 100%
  assertion result.regional_bonus_amount = $100.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCM4Bracket175000Exact:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket175000Exact:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $175,000.00
  definition result.theoretical_taxable_base equals $175,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 95%
  assertion result.regional_bonus_amount = $95.00
  assertion result.net_tax = $5.00
```

```catala
#[test]
declaration scope CoderCM4Bracket175000Above:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket175000Above:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $175,000.01
  definition result.theoretical_taxable_base equals $175,000.01
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 95%
  assertion result.regional_bonus_amount = $95.00
  assertion result.net_tax = $5.00
```

```catala
#[test]
declaration scope CoderCM4Bracket225000Below:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket225000Below:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $224,999.99
  definition result.theoretical_taxable_base equals $224,999.99
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 95%
  assertion result.regional_bonus_amount = $95.00
  assertion result.net_tax = $5.00
```

```catala
#[test]
declaration scope CoderCM4Bracket225000Exact:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket225000Exact:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $225,000.00
  definition result.theoretical_taxable_base equals $225,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 90%
  assertion result.regional_bonus_amount = $90.00
  assertion result.net_tax = $10.00
```

```catala
#[test]
declaration scope CoderCM4Bracket225000Above:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket225000Above:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $225,000.01
  definition result.theoretical_taxable_base equals $225,000.01
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 90%
  assertion result.regional_bonus_amount = $90.00
  assertion result.net_tax = $10.00
```

```catala
#[test]
declaration scope CoderCM4Bracket275000Below:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket275000Below:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $274,999.99
  definition result.theoretical_taxable_base equals $274,999.99
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 90%
  assertion result.regional_bonus_amount = $90.00
  assertion result.net_tax = $10.00
```

```catala
#[test]
declaration scope CoderCM4Bracket275000Exact:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket275000Exact:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $275,000.00
  definition result.theoretical_taxable_base equals $275,000.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $85.00
  assertion result.net_tax = $15.00
```

```catala
#[test]
declaration scope CoderCM4Bracket275000Above:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket275000Above:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $275,000.01
  definition result.theoretical_taxable_base equals $275,000.01
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $85.00
  assertion result.net_tax = $15.00
```

```catala
#[test]
declaration scope CoderCM4Bracket300000Below:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket300000Below:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $299,999.99
  definition result.theoretical_taxable_base equals $299,999.99
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 85%
  assertion result.regional_bonus_amount = $85.00
  assertion result.net_tax = $15.00
```

```catala
#[test]
declaration scope CoderCM4Bracket300000Exact:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket300000Exact:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 80%
  assertion result.regional_bonus_amount = $80.00
  assertion result.net_tax = $20.00
```

```catala
#[test]
declaration scope CoderCM4Bracket300000Above:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Bracket300000Above:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.reduced_taxable_base equals $300,000.01
  definition result.theoretical_taxable_base equals $300,000.01
  definition result.theoretical_tax_liability equals $100.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 80%
  assertion result.regional_bonus_amount = $80.00
  assertion result.net_tax = $20.00
```

```catala
#[test]
declaration scope CoderCM4Partner0:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Partner0:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCM4Partner1:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Partner1:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCM4Partner2:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Partner2:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 80%
  assertion result.regional_bonus_amount = $80.00
  assertion result.net_tax = $20.00
```

```catala
#[test]
declaration scope CoderCM4Partner3:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Partner3:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 80%
  assertion result.regional_bonus_amount = $80.00
  assertion result.net_tax = $20.00
```

```catala
#[test]
declaration scope CoderCM4NoInstrument:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4NoInstrument:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCM4Foster:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Foster:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 80%
  assertion result.regional_bonus_amount = $80.00
  assertion result.net_tax = $20.00
```

```catala
#[test]
declaration scope CoderCM4ProtectedOnly:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4ProtectedOnly:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $47.50
  assertion result.net_tax = $52.50
```

```catala
#[test]
declaration scope CoderCM4BothCauses:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4BothCauses:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 80%
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
```

```catala
#[test]
declaration scope CoderCM4ProtectedAll:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4ProtectedAll:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $95.00
  assertion result.net_tax = $5.00
```

```catala
#[test]
declaration scope CoderCM4Exhausted:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Exhausted:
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
  definition result.prior_deductions equals $101.00
  assertion result.tax_liability = $100.00
  assertion result.bonus_rate = 80%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCM4Prorated:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4Prorated:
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
  definition result.prior_deductions equals $10.00
  assertion result.tax_liability = $50.00
  assertion result.bonus_rate = 80%
  assertion result.regional_bonus_amount = $32.00
  assertion result.net_tax = $8.00
```

```catala
#[test]
declaration scope CoderCM4CurrentBracket:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4CurrentBracket:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $25.00
  assertion result.bonus_rate = 100%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCM4HalfCent:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope CoderCM4HalfCent:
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
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```
