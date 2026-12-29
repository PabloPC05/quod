> Using Isd_comunitat_valenciana_donation_business

# W8-CV-04 · Oracle · 10 bis.1, 10 bis.2.c

```catala
#[test]
declaration scope Test_Isd_CV04_Ordinary_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Ordinary_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $990.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Secondary_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Secondary_Oracle:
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
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Farm_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Farm_Oracle:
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
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $990.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_FarmInactive_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_FarmInactive_Oracle:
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
  definition result.main_income_source equals false
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_FarmSold_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_FarmSold_Oracle:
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
  definition result.retention_met equals false
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Inactive_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Inactive_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Sold_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Sold_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Loss_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Loss_Oracle:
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
  definition result.substantial_value_loss equals true
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyLoss_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyLoss_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $990.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyDegree0_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyDegree0_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Degree0_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Degree0_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyDegree2_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyDegree2_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 2
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Degree2_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Degree2_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 2
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $990.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyDegree3_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyDegree3_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 3
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Degree3_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Degree3_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 3
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $990.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyDegree4_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyDegree4_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 4
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Degree4_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Degree4_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 4
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $990.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyDegree5_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyDegree5_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 5
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Degree5_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Degree5_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 5
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_FarmFourth_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_FarmFourth_Oracle:
  definition result.accrual_date equals |2026-08-12|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 4
  definition result.no_descendants equals true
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $990.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Parent_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Parent_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals true
  definition result.parent_or_adopter equals true
  definition result.collateral_degree equals 0
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $990.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_DescendantsPresent_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_DescendantsPresent_Oracle:
  definition result.accrual_date equals |2026-08-31|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 2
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyGrandparent_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyGrandparent_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals true
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Grandparent_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Grandparent_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals true
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals true
  definition result.child_or_adopted equals false
  definition result.no_children equals true
  definition result.grandchild_of_predeceased_child equals false
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.activity_personally_exercised equals true
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $990.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyFarmerChild_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyFarmerChild_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals true
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 0
  definition result.no_descendants equals false
  definition result.child_or_adopted equals true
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $990.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyFarmerSpouse_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyFarmerSpouse_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyFarmerGrandchild_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyFarmerGrandchild_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $990.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyFarmerParent_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyFarmerParent_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals true
  definition result.parent_or_adopter equals true
  definition result.collateral_degree equals 0
  definition result.no_descendants equals true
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $990.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Retired59_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Retired59_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $990.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Retired60_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Retired60_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $900.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Retired61_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Retired61_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $900.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Retired63_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Retired63_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $900.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Retired64_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Retired64_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $900.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Retired65_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Retired65_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $990.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Retired66_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Retired66_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $990.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Incapacity_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_Incapacity_Oracle:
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
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $990.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_NoSubstitute_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_NoSubstitute_Oracle:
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
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyPersonal_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyPersonal_Oracle:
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
  definition result.retirement_age equals Present content 64
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals true
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $900.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_LegacyOther_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_LegacyOther_Oracle:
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
  definition result.retirement_age equals Present content 64
  definition result.activity_personally_exercised equals false
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals false
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_FarmRetired_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_FarmRetired_Oracle:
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
  definition result.main_income_source equals false
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals true
  definition result.recipient_personally_qualifies equals false
  definition result.business_net_value equals $1,000.00
  definition result.agricultural_business equals true
  assertion result.family_business_reduction = $0.00
  assertion result.agricultural_reduction = $900.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_BusinessBelowZero_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_BusinessBelowZero_Oracle:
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
declaration scope Test_Isd_CV04_BusinessAtZero_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_BusinessAtZero_Oracle:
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
declaration scope Test_Isd_CV04_BusinessAboveZero_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationBusiness

scope Test_Isd_CV04_BusinessAboveZero_Oracle:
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
declaration scope Test_Isd_CV04_IndividualZero_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_IndividualZero_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_IndividualBelow_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_IndividualBelow_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.0499
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_IndividualAt_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_IndividualAt_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_IndividualAbove_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_IndividualAbove_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.0501
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_IndividualWhole_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_IndividualWhole_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 1.0
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_JointZero_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_JointZero_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.0
  definition result.family_participation equals 0.0
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_JointBelow_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_JointBelow_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.01
  definition result.family_participation equals 0.1999
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_JointAt_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_JointAt_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.01
  definition result.family_participation equals 0.2
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_JointAbove_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_JointAbove_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.01
  definition result.family_participation equals 0.2001
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_JointWhole_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_JointWhole_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.01
  definition result.family_participation equals 1.0
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_PassiveZero_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_PassiveZero_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_PassiveBelow_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_PassiveBelow_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.4999
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_PassiveAt_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_PassiveAt_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.5
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_PassiveAbove_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_PassiveAbove_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.5001
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_PassiveWhole_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_PassiveWhole_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 1.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_EquityBelowZero_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_EquityBelowZero_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals -$0.01
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_EquityAtZero_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_EquityAtZero_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $0.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_EquityAboveZero_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_EquityAboveZero_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $0.01
  assertion result.share_reduction = $990.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_NoAssets_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_NoAssets_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $0.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_NetDebt_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_NetDebt_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals -$0.01
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Third_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_Third_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $1.00
  definition result.entity_net_equity equals $3.00
  assertion result.share_reduction = $330.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_IndividualFour_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_IndividualFour_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.04
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_IndividualSix_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_IndividualSix_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.06
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_JointNineteen_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_JointNineteen_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.01
  definition result.family_participation equals 0.19
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_JointTwentyOne_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_JointTwentyOne_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.01
  definition result.family_participation equals 0.21
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_PassiveFortyNine_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_PassiveFortyNine_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.49
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_PassiveFiftyOne_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_PassiveFiftyOne_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.51
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_JointLegacySecond_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_JointLegacySecond_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.01
  definition result.family_participation equals 0.2
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_JointLegacyThirdExcluded_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_JointLegacyThirdExcluded_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.01
  definition result.family_participation equals 0.19
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_JointReformFourth_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_JointReformFourth_Oracle:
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
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.01
  definition result.family_participation equals 0.2
  definition result.joint_holding equals true
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_SharesFourth_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_SharesFourth_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 4
  definition result.no_descendants equals true
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_SharesLegacyFourth_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_SharesLegacyFourth_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.spouse_or_descendant equals false
  definition result.ascendant equals false
  definition result.parent_or_adopter equals false
  definition result.collateral_degree equals 4
  definition result.no_descendants equals true
  definition result.retired_or_incapacitated equals false
  definition result.retirement_age equals Absent
  definition result.main_income_source equals true
  definition result.retention_met equals true
  definition result.substantial_value_loss equals false
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_SharesLost_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_SharesLost_Oracle:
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
  definition result.substantial_value_loss equals true
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals false
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Without_operating_business_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_Without_operating_business_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals false
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Without_management_exercised_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_Without_management_exercised_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Without_main_income_source_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_Without_main_income_source_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_Without_retention_met_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_Without_retention_met_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals true
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_SharesRetired59_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_SharesRetired59_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_SharesRetired60_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_SharesRetired60_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $675.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_SharesRetired61_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_SharesRetired61_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $675.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_SharesRetired63_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_SharesRetired63_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $675.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_SharesRetired64_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_SharesRetired64_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $675.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_SharesRetired65_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_SharesRetired65_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_SharesRetired66_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_SharesRetired66_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $742.50
```

```catala
#[test]
declaration scope Test_Isd_CV04_SharesLegacyPersonal_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_SharesLegacyPersonal_Oracle:
  definition result.accrual_date equals |2026-08-10|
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
  definition result.acquirer_meets_substitution equals false
  definition result.recipient_personally_qualifies equals true
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.05
  definition result.family_participation equals 0.0
  definition result.joint_holding equals false
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $675.00
```

```catala
#[test]
declaration scope Test_Isd_CV04_JointNoSubstitution_Oracle:
  output result scope Isd_comunitat_valenciana_donation_business.IsdComunitatValencianaDonationShares

scope Test_Isd_CV04_JointNoSubstitution_Oracle:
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
  definition result.share_value equals $1,000.00
  definition result.individual_participation equals 0.01
  definition result.family_participation equals 0.2
  definition result.joint_holding equals true
  definition result.management_exercised equals false
  definition result.operating_business equals true
  definition result.legacy_passive_assets_share equals 0.0
  definition result.eligible_assets_net_of_debt equals $750.00
  definition result.entity_net_equity equals $1,000.00
  assertion result.share_reduction = $0.00
```
