> Using Isd_comunitat_valenciana_inheritance_bonus
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CV-09 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCV9Date0:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Date0:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-05-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCV9Date1:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Date1:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-06-01|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope CoderCV9Date2:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Date2:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-06-02|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope CoderCV9Date3:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Date3:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-10|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope CoderCV9Date4:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Date4:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-11|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope CoderCV9Date5:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Date5:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-12|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope CoderCV9Affinity:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Affinity:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCV9Partial:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Partial:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $50.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $20.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $10.00
  assertion result.net_tax = $70.00
```

```catala
#[test]
declaration scope CoderCV9AfterNotice:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9AfterNotice:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $0.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope CoderCV9Exhausted:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Exhausted:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $125.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCV9Severe:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Severe:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
```

```catala
#[test]
declaration scope CoderCV9Moderate:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Moderate:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Between33And65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $25.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope CoderCV9Mental:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Mental:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-06-01|
  definition result.taxpayer_disability_level equals Between33And65
  definition result.permanent_mental_disability equals true
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
```

```catala
#[test]
declaration scope CoderCV9Kinship:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Kinship:
  definition result.relationship_group equals GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
```

```catala
#[test]
declaration scope CoderCV9Overlap:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Overlap:
  definition result.relationship_group equals GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100.00
  definition result.reduced_taxable_base equals $100.00
  definition result.tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
```

```catala
#[test]
declaration scope CoderCV9Liability0Below:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Liability0Below:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $0.00
  definition result.reduced_taxable_base equals $0.00
  definition result.tax_liability equals -$0.01
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCV9Liability0Exact:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Liability0Exact:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $0.00
  definition result.reduced_taxable_base equals $0.00
  definition result.tax_liability equals $0.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope CoderCV9Liability0Above:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9Liability0Above:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $0.01
  definition result.reduced_taxable_base equals $0.01
  definition result.tax_liability equals $0.01
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.01
```

```catala
#[test]
declaration scope CoderCV9HalfCent:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope CoderCV9HalfCent:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $1.00
  definition result.reduced_taxable_base equals $1.00
  definition result.tax_liability equals $0.02
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 25%
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.02
```
