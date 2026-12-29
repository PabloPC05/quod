> Using Isd_comunitat_valenciana_filing_and_relationship
> Using Isd_state_tariff_and_tax

# W8-CV-01 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCV1Gift:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope CoderCV1Gift:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-01-31|
  definition result.partner_meets_regional_law equals true
  definition result.registered_partner equals false
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-01-31|
  definition result.breach_date equals Absent
  assertion result.ordinary_filing_deadline = |2026-02-28|
  assertion result.regularization_deadline = Absent
  assertion result.treated_as_spouse = false
  assertion result.effective_relationship_group = GroupIII
```

```catala
#[test]
declaration scope CoderCV1Insurance:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope CoderCV1Insurance:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.partner_meets_regional_law equals true
  definition result.registered_partner equals true
  definition result.death_or_life_insurance equals true
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-08-31|
  definition result.breach_date equals Present content |2027-01-31|
  assertion result.ordinary_filing_deadline = |2027-02-28|
  assertion result.regularization_deadline = Present content |2027-02-28|
  assertion result.treated_as_spouse = true
  assertion result.effective_relationship_group = GroupII
```

```catala
#[test]
declaration scope CoderCV1Usufruct:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope CoderCV1Usufruct:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-03-31|
  definition result.partner_meets_regional_law equals false
  definition result.registered_partner equals false
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals true
  definition result.filing_start_date equals |2026-03-31|
  definition result.breach_date equals Present content |2028-01-31|
  assertion result.ordinary_filing_deadline = |2026-09-30|
  assertion result.regularization_deadline = Present content |2028-02-29|
  assertion result.treated_as_spouse = false
  assertion result.effective_relationship_group = GroupIII
```

```catala
#[test]
declaration scope CoderCV1Judgment:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope CoderCV1Judgment:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-12-01|
  definition result.partner_meets_regional_law equals true
  definition result.registered_partner equals true
  definition result.death_or_life_insurance equals true
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-12-31|
  definition result.breach_date equals Absent
  assertion result.ordinary_filing_deadline = |2027-06-30|
  assertion result.regularization_deadline = Absent
  assertion result.treated_as_spouse = true
  assertion result.effective_relationship_group = GroupII
```

```catala
#[test]
declaration scope CoderCV1Ordinary:
  output result scope Isd_comunitat_valenciana_filing_and_relationship.IsdComunitatValencianaFilingAndRelationship

scope CoderCV1Ordinary:
  definition result.relationship_group equals GroupIII
  definition result.accrual_date equals |2026-06-15|
  definition result.partner_meets_regional_law equals false
  definition result.registered_partner equals true
  definition result.death_or_life_insurance equals false
  definition result.consolidation_on_death equals false
  definition result.filing_start_date equals |2026-06-15|
  definition result.breach_date equals Present content |2026-09-30|
  assertion result.ordinary_filing_deadline = |2026-07-15|
  assertion result.regularization_deadline = Present content |2026-10-30|
  assertion result.treated_as_spouse = false
  assertion result.effective_relationship_group = GroupIII
```
