> Using Isd_comunitat_valenciana_filing_and_relationship
> Using Isd_state_tariff_and_tax

# W8-CV-01 · Oracle · 12 ter, 12 quáter

```catala
#[test]
declaration scope Test_Isd_CV01_GiftJan27_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_GiftJan27_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-01-27|
  definition result.partner_meets_regional_law equals false
  definition result.registered_partner equals false
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-01-27|
  definition result.breach_date equals Absent
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion result.treated_as_spouse = false
  assertion result.ordinary_filing_deadline = |2026-02-27|
  assertion result.regularization_deadline = Absent
```

```catala
#[test]
declaration scope Test_Isd_CV01_GiftJan28_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_GiftJan28_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-01-28|
  definition result.partner_meets_regional_law equals false
  definition result.registered_partner equals false
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-01-28|
  definition result.breach_date equals Absent
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion result.treated_as_spouse = false
  assertion result.ordinary_filing_deadline = |2026-02-28|
  assertion result.regularization_deadline = Absent
```

```catala
#[test]
declaration scope Test_Isd_CV01_GiftJan29_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_GiftJan29_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-01-29|
  definition result.partner_meets_regional_law equals false
  definition result.registered_partner equals false
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-01-29|
  definition result.breach_date equals Absent
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion result.treated_as_spouse = false
  assertion result.ordinary_filing_deadline = |2026-02-28|
  assertion result.regularization_deadline = Absent
```

```catala
#[test]
declaration scope Test_Isd_CV01_GiftJan31_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_GiftJan31_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-01-31|
  definition result.partner_meets_regional_law equals false
  definition result.registered_partner equals false
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-01-31|
  definition result.breach_date equals Absent
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion result.treated_as_spouse = false
  assertion result.ordinary_filing_deadline = |2026-02-28|
  assertion result.regularization_deadline = Absent
```

```catala
#[test]
declaration scope Test_Isd_CV01_GiftYearEnd_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_GiftYearEnd_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-12-31|
  definition result.partner_meets_regional_law equals false
  definition result.registered_partner equals false
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-12-31|
  definition result.breach_date equals Absent
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion result.treated_as_spouse = false
  assertion result.ordinary_filing_deadline = |2027-01-31|
  assertion result.regularization_deadline = Absent
```

```catala
#[test]
declaration scope Test_Isd_CV01_DeathAug27_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_DeathAug27_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-27|
  definition result.partner_meets_regional_law equals true
  definition result.registered_partner equals true
  definition result.death_or_life_insurance equals true
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-08-27|
  definition result.breach_date equals Present content |2028-01-31|
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion result.treated_as_spouse = true
  assertion result.ordinary_filing_deadline = |2027-02-27|
  assertion result.regularization_deadline = Present content |2028-02-29|
```

```catala
#[test]
declaration scope Test_Isd_CV01_DeathAug28_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_DeathAug28_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-28|
  definition result.partner_meets_regional_law equals true
  definition result.registered_partner equals true
  definition result.death_or_life_insurance equals true
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-08-28|
  definition result.breach_date equals Present content |2028-01-31|
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion result.treated_as_spouse = true
  assertion result.ordinary_filing_deadline = |2027-02-28|
  assertion result.regularization_deadline = Present content |2028-02-29|
```

```catala
#[test]
declaration scope Test_Isd_CV01_DeathAug29_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_DeathAug29_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-29|
  definition result.partner_meets_regional_law equals true
  definition result.registered_partner equals true
  definition result.death_or_life_insurance equals true
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-08-29|
  definition result.breach_date equals Present content |2028-01-31|
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion result.treated_as_spouse = true
  assertion result.ordinary_filing_deadline = |2027-02-28|
  assertion result.regularization_deadline = Present content |2028-02-29|
```

```catala
#[test]
declaration scope Test_Isd_CV01_DeathAug31_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_DeathAug31_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.partner_meets_regional_law equals true
  definition result.registered_partner equals true
  definition result.death_or_life_insurance equals true
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-08-31|
  definition result.breach_date equals Present content |2028-01-31|
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion result.treated_as_spouse = true
  assertion result.ordinary_filing_deadline = |2027-02-28|
  assertion result.regularization_deadline = Present content |2028-02-29|
```

```catala
#[test]
declaration scope Test_Isd_CV01_Breach29_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_Breach29_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.partner_meets_regional_law equals false
  definition result.registered_partner equals false
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-08-31|
  definition result.breach_date equals Present content |2027-01-29|
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion result.treated_as_spouse = false
  assertion result.ordinary_filing_deadline = |2026-09-30|
  assertion result.regularization_deadline = Present content |2027-02-28|
```

```catala
#[test]
declaration scope Test_Isd_CV01_Breach30_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_Breach30_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.partner_meets_regional_law equals false
  definition result.registered_partner equals false
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-08-31|
  definition result.breach_date equals Present content |2027-01-30|
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion result.treated_as_spouse = false
  assertion result.ordinary_filing_deadline = |2026-09-30|
  assertion result.regularization_deadline = Present content |2027-02-28|
```

```catala
#[test]
declaration scope Test_Isd_CV01_Breach31_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_Breach31_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.partner_meets_regional_law equals false
  definition result.registered_partner equals false
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-08-31|
  definition result.breach_date equals Present content |2027-01-31|
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion result.treated_as_spouse = false
  assertion result.ordinary_filing_deadline = |2026-09-30|
  assertion result.regularization_deadline = Present content |2027-02-28|
```

```catala
#[test]
declaration scope Test_Isd_CV01_Consolidation_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_Consolidation_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.partner_meets_regional_law equals false
  definition result.registered_partner equals true
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals true
  definition result.filing_start_date equals |2026-08-31|
  definition result.breach_date equals Absent
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion result.treated_as_spouse = false
  assertion result.ordinary_filing_deadline = |2027-02-28|
  assertion result.regularization_deadline = Absent
```

```catala
#[test]
declaration scope Test_Isd_CV01_FinalJudgment_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_FinalJudgment_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.partner_meets_regional_law equals true
  definition result.registered_partner equals false
  definition result.death_or_life_insurance equals true
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-09-30|
  definition result.breach_date equals Present content |2027-04-30|
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion result.treated_as_spouse = false
  assertion result.ordinary_filing_deadline = |2027-03-30|
  assertion result.regularization_deadline = Present content |2027-05-30|
```

```catala
#[test]
declaration scope Test_Isd_CV01_GroupI_Oracle:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope Test_Isd_CV01_GroupI_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.partner_meets_regional_law equals false
  definition result.registered_partner equals false
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-08-31|
  definition result.breach_date equals Present content |2026-10-31|
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  assertion result.treated_as_spouse = false
  assertion result.ordinary_filing_deadline = |2026-09-30|
  assertion result.regularization_deadline = Present content |2026-11-30|
```
