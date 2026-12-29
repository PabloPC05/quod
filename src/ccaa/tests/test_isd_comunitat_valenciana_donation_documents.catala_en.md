> Using Isd_comunitat_valenciana_donation_documents

# W8-CV-02 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCV2Digital0Below:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Digital0Below:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals -$0.01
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
declaration scope CoderCV2Digital0Exact:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Digital0Exact:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $0.00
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
declaration scope CoderCV2Digital0Above:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Digital0Above:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $0.01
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
declaration scope CoderCV2Digital4000Below:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Digital4000Below:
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
declaration scope CoderCV2Digital4000Exact:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Digital4000Exact:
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
declaration scope CoderCV2Digital4000Above:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Digital4000Above:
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
declaration scope CoderCV2Accumulated:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Accumulated:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals false
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $1,000.00
  definition result.previous_gifts_three_years equals $3,000.00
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
declaration scope CoderCV2Exceeded:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Exceeded:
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
declaration scope CoderCV2Vehicle:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Vehicle:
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
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = true
  assertion result.disability_document_met = true
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = true
```

```catala
#[test]
declaration scope CoderCV2Professional:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Professional:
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
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = false
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope CoderCV2Mandatory:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Mandatory:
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
declaration scope CoderCV2NoFunds:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2NoFunds:
  definition result.accrual_date equals |2026-08-12|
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
declaration scope CoderCV2Deposit:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Deposit:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals true
  definition result.cash_gift equals false
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals true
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
declaration scope CoderCV2Purpose:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Purpose:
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
declaration scope CoderCV2LegacyPrivate:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2LegacyPrivate:
  definition result.accrual_date equals |2026-08-10|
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
  definition result.legacy_funds_proof equals true
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = true
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope CoderCV2LegacyPublic:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2LegacyPublic:
  definition result.accrual_date equals |2026-08-10|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals true
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $4,000.00
  definition result.previous_gifts_three_years equals $0.00
  definition result.qualified_signature equals true
  definition result.public_form_mandatory equals false
  definition result.funds_evidence_met equals false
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
declaration scope CoderCV2LegacyFunds:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2LegacyFunds:
  definition result.accrual_date equals |2026-08-10|
  definition result.ordinary_filing_deadline equals |2026-09-11|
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
declaration scope CoderCV2Public10:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Public10:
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
declaration scope CoderCV2Public11:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Public11:
  definition result.accrual_date equals |2026-08-11|
  definition result.ordinary_filing_deadline equals |2026-09-11|
  definition result.public_document_date equals Present content |2026-09-11|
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
declaration scope CoderCV2Public12:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2Public12:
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
  definition result.housing_purpose_stated equals true
  definition result.public_deed equals false
  assertion result.relationship_document_met = false
  assertion result.disability_document_met = false
  assertion result.housing_document_met = false
  assertion result.bonus_document_met = false
```

```catala
#[test]
declaration scope CoderCV2MonthEnd:
  output result scope Isd_comunitat_valenciana_donation_documents.IsdComunitatValencianaDonationDocuments

scope CoderCV2MonthEnd:
  definition result.accrual_date equals |2026-08-31|
  definition result.ordinary_filing_deadline equals |2026-09-30|
  definition result.public_document_date equals Absent
  definition result.original_public_document equals true
  definition result.cash_gift equals true
  definition result.private_registered_vehicle equals false
  definition result.article_twelve_deposit equals false
  definition result.current_gift_value equals $5,000.00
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
