> Using Isd_comunitat_valenciana_donation_documents

# W8-CV-02 · Oracle · 10 bis.2.a–b, 12 bis.4

```catala
#[test]
declaration scope Test_Isd_CV02_BelowLimit_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_BelowLimit_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $3,999.99
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = true
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_AtLimit_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_AtLimit_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = true
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_AboveLimit_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_AboveLimit_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.01
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = false
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope Test_Isd_CV02_BelowHistory_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_BelowHistory_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals -$0.01
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = false
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope Test_Isd_CV02_AtHistory_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_AtHistory_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = true
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_AboveHistory_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_AboveHistory_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.01
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = false
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope Test_Isd_CV02_PriorTranche_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_PriorTranche_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $3,500.00
  definition result.previous_gifts_three_years equals $500.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = true
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_Before_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_Before_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.ordinary_filing_deadline equals |2026-09-10|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = true
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope Test_Isd_CV02_After_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_After_Oracle:
  definition result.accrual_date equals |2026-08-12|
  definition result.ordinary_filing_deadline equals |2026-09-12|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = true
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_MissingFunds_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_MissingFunds_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals false
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = false
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope Test_Isd_CV02_Deadline_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_Deadline_Oracle:
  definition result.accrual_date equals |2026-08-31|
  definition result.ordinary_filing_deadline equals |2026-09-30|
  definition result.public_document_date equals Present content |2026-09-30|
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $5,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals false
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals true
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = true
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_Early_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_Early_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Present content |2026-09-10|
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals false
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_Late_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_Late_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Present content |2026-09-12|
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals false
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals false
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = false
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope Test_Isd_CV02_Mandatory_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_Mandatory_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals true
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = false
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope Test_Isd_CV02_NoPurpose_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_NoPurpose_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals false
  definition result.public_deed equals false
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_Vehicle_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_Vehicle_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals false
  definition result.private_registered_vehicle equals true
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals false
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals false
  definition result.public_deed equals false
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_ProfessionalVehicle_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_ProfessionalVehicle_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals false
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals false
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = false
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope Test_Isd_CV02_Deposit_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_Deposit_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals true
  definition result.cash_gift equals false
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals true
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals false
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals false
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals false
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = false
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope Test_Isd_CV02_Original_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_Original_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals true
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $10,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals false
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals true
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = true
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_JustAboveWithPublicForm_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_JustAboveWithPublicForm_Oracle:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals true
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.01
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals true
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = true
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_DigitalWithoutInstrument_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_DigitalWithoutInstrument_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.ordinary_filing_deadline equals |2026-09-10|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals false
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = true
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope Test_Isd_CV02_LegacyDeed_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_LegacyDeed_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.ordinary_filing_deadline equals |2026-09-10|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals true
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals true
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals true
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = true
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_LegacyTimely_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_LegacyTimely_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.ordinary_filing_deadline equals |2026-09-10|
  definition result.public_document_date equals Present content |2026-09-10|
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals true
  definition result.legacy_funds_proof equals true
  definition result.housing_purpose_stated equals false
  definition result.public_deed equals false
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope Test_Isd_CV02_LegacyNoFunds_Oracle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope Test_Isd_CV02_LegacyNoFunds_Oracle:
  definition result.accrual_date equals |2026-08-10|
  definition result.ordinary_filing_deadline equals |2026-09-10|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals true
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals false
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals false
  definition result.legacy_funds_proof equals false
  definition result.housing_purpose_stated equals false
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = true
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```
