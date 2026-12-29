> Using Isd_comunitat_valenciana_inheritance_business

# W8-CV-03 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCV3Tiny0Below:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Tiny0Below:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals -$0.01
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Tiny0Exact:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Tiny0Exact:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $0.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Tiny0Above:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Tiny0Above:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $0.01
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.01
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Degree2Day0:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Degree2Day0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 2
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Degree3Day0:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Degree3Day0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 3
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Degree4Day0:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Degree4Day0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 4
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Degree5Day0:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Degree5Day0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 5
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3ShareValueLoss0:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3ShareValueLoss0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals true
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3ValueLoss0:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3ValueLoss0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals true
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Degree2Day1:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Degree2Day1:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 2
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Degree3Day1:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Degree3Day1:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 3
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Degree4Day1:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Degree4Day1:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 4
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Degree5Day1:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Degree5Day1:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 5
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3ShareValueLoss1:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3ShareValueLoss1:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals true
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3ValueLoss1:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3ValueLoss1:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals true
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Degree2Day2:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Degree2Day2:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 2
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Degree3Day2:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Degree3Day2:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 3
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Degree4Day2:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Degree4Day2:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 4
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Degree5Day2:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Degree5Day2:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 5
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3ShareValueLoss2:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3ShareValueLoss2:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals true
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3ValueLoss2:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3ValueLoss2:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals true
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Retirement59:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Retirement59:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 59
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3RetirementShares59:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3RetirementShares59:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 59
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3Retirement60:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Retirement60:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 60
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $90.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3RetirementShares60:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3RetirementShares60:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 60
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $30.00
```

```catala
#[test]
declaration scope CoderCV3Retirement61:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Retirement61:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 61
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $90.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3RetirementShares61:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3RetirementShares61:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 61
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $30.00
```

```catala
#[test]
declaration scope CoderCV3Retirement63:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Retirement63:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 63
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $90.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3RetirementShares63:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3RetirementShares63:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 63
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $30.00
```

```catala
#[test]
declaration scope CoderCV3Retirement64:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Retirement64:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 64
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $90.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3RetirementShares64:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3RetirementShares64:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 64
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $30.00
```

```catala
#[test]
declaration scope CoderCV3Retirement65:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Retirement65:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 65
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3RetirementShares65:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3RetirementShares65:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 65
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3Retirement66:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Retirement66:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 66
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3RetirementShares66:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3RetirementShares66:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 66
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3OldPersonal:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3OldPersonal:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 61
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals true
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $90.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3OldOther:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3OldOther:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Present content 62
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Incapacity:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Incapacity:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3OldIncapacity:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3OldIncapacity:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals true
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3NoRetention:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3NoRetention:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Secondary:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Secondary:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals false
  definition result.retention_met equals true
  definition result.substantial_value_loss equals true
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $99.00
```

```catala
#[test]
declaration scope CoderCV3MainAgricultural:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3MainAgricultural:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Inactive:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Inactive:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Survivor:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3Survivor:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals true
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $99.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3SurvivorInactive:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceBusiness

scope CoderCV3SurvivorInactive:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.surviving_spouse_assets_awarded equals true
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Individual0:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Individual0:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Individual1:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Individual1:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.0499
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Individual2:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Individual2:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3Individual3:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Individual3:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.0501
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3Individual4:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Individual4:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 1.0
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3Family0:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Family0:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Family1:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Family1:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.1999
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Family2:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Family2:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.2
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3Family3:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Family3:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.2001
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3Family4:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Family4:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 1.0
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3Passive0:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Passive0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3Passive1:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Passive1:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.4999
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3Passive2:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Passive2:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.5
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $33.00
```

```catala
#[test]
declaration scope CoderCV3Passive3:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Passive3:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.5001
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Passive4:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Passive4:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 1.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3NoManagement:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3NoManagement:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3NoIncome:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3NoIncome:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals false
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3PassiveEntity:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3PassiveEntity:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals false
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3FamilyNoSubstitution:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3FamilyNoSubstitution:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals true
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.2
  definition result.joint_holding equals true
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3ZeroEquity:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3ZeroEquity:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $0.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3NegativeEquity:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3NegativeEquity:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals -$1.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Debt:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Debt:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals -$1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV3Capped:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Capped:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $4.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $99.00
```

```catala
#[test]
declaration scope CoderCV3Lost:
  output result scope Isd_comunitat_valenciana_inheritance_business.IsdComunitatValencianaInheritanceShares

scope CoderCV3Lost:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $100.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $0.00
```
