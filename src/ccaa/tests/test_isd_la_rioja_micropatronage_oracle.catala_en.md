> Using Isd_la_rioja_micropatronage

# W8-LR-07 · ISD 2026 · La Rioja · Donaciones · micromecenazgo

Se distinguen el máximo individual de 1.000 €, el saldo anual de 10.000 € y la opción de presentar en enero siguiente. La documentación de la entrega dineraria difiere de la exigida para bienes y usufructos.

```catala
#[test]
declaration scope Test_W8LR07_GiftZero_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_GiftZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true
```

```catala
#[test]
declaration scope Test_W8LR07_GiftCent_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_GiftCent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.01
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true
```

```catala
#[test]
declaration scope Test_W8LR07_GiftBelow_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_GiftBelow_Oracle:
  definition result.taxable_base equals $999.99
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $999.99
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true
```

```catala
#[test]
declaration scope Test_W8LR07_GiftAt_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_GiftAt_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true
```

```catala
#[test]
declaration scope Test_W8LR07_GiftUnregistered_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_GiftUnregistered_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals false
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.00
  assertion result.joint_filing_available = false
  assertion result.joint_filing_compliant = false
```

```catala
#[test]
declaration scope Test_W8LR07_GiftOtherPurpose_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_GiftOtherPurpose_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals false
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.00
  assertion result.joint_filing_available = false
  assertion result.joint_filing_compliant = false
```

```catala
#[test]
declaration scope Test_W8LR07_GiftLastCent_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_GiftLastCent_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $9,999.99
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.01
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true
```

```catala
#[test]
declaration scope Test_W8LR07_GiftYearLimit_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_GiftYearLimit_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $10,000.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true
```

```catala
#[test]
declaration scope Test_W8LR07_GiftOverYearLimit_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_GiftOverYearLimit_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $10,000.01
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true
```

```catala
#[test]
declaration scope Test_W8LR07_GiftPartial_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_GiftPartial_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $9,750.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $250.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true
```

```catala
#[test]
declaration scope Test_W8LR07_NegativeNetOutsideCensus_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_NegativeNetOutsideCensus_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.registered_patronage_recipient equals false
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.00
  assertion result.joint_filing_available = false
  assertion result.joint_filing_compliant = false
```

```catala
#[test]
declaration scope Test_W8LR07_CentOverIndividualCap_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_CentOverIndividualCap_Oracle:
  definition result.taxable_base equals $1,000.01
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = false
  assertion result.joint_filing_compliant = false
  assertion result.patronage_reduction - $1,000.01 = -$0.01
```

## Artículo 41 bis · Enero completo y documentación

```catala
#[test]
declaration scope Test_W8LR07_FilingNotFiled_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_FilingNotFiled_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Absent
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false
```

```catala
#[test]
declaration scope Test_W8LR07_FilingTooEarly_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_FilingTooEarly_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2026-12-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false
```

```catala
#[test]
declaration scope Test_W8LR07_FilingJanuaryTwo_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_FilingJanuaryTwo_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-02|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true
```

```catala
#[test]
declaration scope Test_W8LR07_FilingJanuaryThirty_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_FilingJanuaryThirty_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-30|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true
```

```catala
#[test]
declaration scope Test_W8LR07_FilingJanuaryEnd_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_FilingJanuaryEnd_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true
```

```catala
#[test]
declaration scope Test_W8LR07_FilingTooLate_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_FilingTooLate_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-02-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false
```

```catala
#[test]
declaration scope Test_W8LR07_FilingWrongYear_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_FilingWrongYear_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2028-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false
```

```catala
#[test]
declaration scope Test_W8LR07_FilingNoDonor_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_FilingNoDonor_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals false
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false
```

```catala
#[test]
declaration scope Test_W8LR07_FilingNoPurpose_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_FilingNoPurpose_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals false
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false
```

```catala
#[test]
declaration scope Test_W8LR07_FilingCashNoDate_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_FilingCashNoDate_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals false
  definition result.authentic_in_kind_document equals true
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false
```

```catala
#[test]
declaration scope Test_W8LR07_FilingInKind_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_FilingInKind_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals false
  definition result.amount_and_date_reported equals false
  definition result.authentic_in_kind_document equals true
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true
```

```catala
#[test]
declaration scope Test_W8LR07_FilingInKindNoDocument_Oracle:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage
scope Test_W8LR07_FilingInKindNoDocument_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals false
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false
```
