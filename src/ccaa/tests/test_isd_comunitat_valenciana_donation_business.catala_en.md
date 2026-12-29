> Using Isd_comunitat_valenciana_donation_business

# W8-CV-04 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCV4Tiny0Below:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Tiny0Below:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Tiny0Exact:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Tiny0Exact:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Tiny0Above:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Tiny0Above:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Degree2Day0:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Degree2Day0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 2
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Degree3Day0:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Degree3Day0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 3
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Degree4Day0:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Degree4Day0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 4
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Degree5Day0:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Degree5Day0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 5
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4ShareValueLoss0:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4ShareValueLoss0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4ValueLoss0:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4ValueLoss0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Degree2Day1:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Degree2Day1:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 2
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Degree3Day1:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Degree3Day1:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 3
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Degree4Day1:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Degree4Day1:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 4
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Degree5Day1:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Degree5Day1:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 5
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4ShareValueLoss1:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4ShareValueLoss1:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4ValueLoss1:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4ValueLoss1:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Degree2Day2:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Degree2Day2:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 2
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Degree3Day2:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Degree3Day2:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 3
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Degree4Day2:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Degree4Day2:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 4
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Degree5Day2:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Degree5Day2:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 5
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4ShareValueLoss2:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4ShareValueLoss2:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4ValueLoss2:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4ValueLoss2:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Retirement59:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Retirement59:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4RetirementShares59:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4RetirementShares59:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Retirement60:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Retirement60:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4RetirementShares60:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4RetirementShares60:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Retirement61:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Retirement61:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4RetirementShares61:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4RetirementShares61:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Retirement63:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Retirement63:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4RetirementShares63:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4RetirementShares63:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Retirement64:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Retirement64:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4RetirementShares64:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4RetirementShares64:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Retirement65:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Retirement65:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4RetirementShares65:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4RetirementShares65:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Retirement66:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Retirement66:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4RetirementShares66:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4RetirementShares66:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4OldPersonal:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4OldPersonal:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4OldOther:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4OldOther:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Incapacity:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Incapacity:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4OldIncapacity:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4OldIncapacity:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4NoRetention:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4NoRetention:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Secondary:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Secondary:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4MainAgricultural:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4MainAgricultural:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Inactive:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4Inactive:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4LegacyGrandchild:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4LegacyGrandchild:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals true
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals false
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $99.00
```

```catala
#[test]
declaration scope CoderCV4LegacyParent:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4LegacyParent:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals true
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals false
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $99.00
```

```catala
#[test]
declaration scope CoderCV4LegacySpouse:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4LegacySpouse:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals false
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $100.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCV4WithDescendants:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4WithDescendants:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals true
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4OldParent:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope CoderCV4OldParent:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals true
  definition result.collateral_degree equals 0
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals false
  definition result.grandchild_of_predeceased_child equals false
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
declaration scope CoderCV4Individual0:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Individual0:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Individual1:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Individual1:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Individual2:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Individual2:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Individual3:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Individual3:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Individual4:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Individual4:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Family0:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Family0:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Family1:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Family1:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Family2:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Family2:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Family3:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Family3:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Family4:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Family4:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Passive0:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Passive0:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Passive1:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Passive1:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Passive2:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Passive2:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Passive3:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Passive3:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Passive4:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Passive4:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4NoManagement:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4NoManagement:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4NoIncome:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4NoIncome:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4PassiveEntity:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4PassiveEntity:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4FamilyNoSubstitution:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4FamilyNoSubstitution:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4ZeroEquity:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4ZeroEquity:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4NegativeEquity:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4NegativeEquity:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Debt:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Debt:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Capped:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Capped:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
declaration scope CoderCV4Lost:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope CoderCV4Lost:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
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
