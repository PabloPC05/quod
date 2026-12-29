> Using Isd_la_rioja_micropatronage

# W8-LR-07 · Pruebas del Coder · ISD 2026 · La Rioja · Donaciones · micromecenazgo

```catala
#[test]
declaration scope Test_W8LR07_Coder_UnitLimit0:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_UnitLimit0:
  definition result.taxable_base equals -$0.01
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.00
  assertion result.joint_filing_available = false
  assertion result.joint_filing_compliant = false

#[test]
declaration scope Test_W8LR07_Coder_UnitLimit1:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_UnitLimit1:
  definition result.taxable_base equals $0.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_UnitLimit2:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_UnitLimit2:
  definition result.taxable_base equals $0.01
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.01
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_UnitLimit3:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_UnitLimit3:
  definition result.taxable_base equals $999.99
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $999.99
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_UnitLimit4:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_UnitLimit4:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_UnitLimit5:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_UnitLimit5:
  definition result.taxable_base equals $1,000.01
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = false
  assertion result.joint_filing_compliant = false

#[test]
declaration scope Test_W8LR07_Coder_AnnualLimit0:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_AnnualLimit0:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_AnnualLimit1:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_AnnualLimit1:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $9,999.99
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.01
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_AnnualLimit2:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_AnnualLimit2:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $10,000.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_AnnualLimit3:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_AnnualLimit3:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $10,000.01
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_January0:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_January0:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Absent
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false

#[test]
declaration scope Test_W8LR07_Coder_January1:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_January1:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2026-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false

#[test]
declaration scope Test_W8LR07_Coder_January2:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_January2:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2026-12-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false

#[test]
declaration scope Test_W8LR07_Coder_January3:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_January3:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_January4:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_January4:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-02|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_January5:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_January5:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-30|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_January6:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_January6:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_January7:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_January7:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-02-01|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false

#[test]
declaration scope Test_W8LR07_Coder_Missing_registered_patronage_recipient:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_Missing_registered_patronage_recipient:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals false
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.00
  assertion result.joint_filing_available = false
  assertion result.joint_filing_compliant = false

#[test]
declaration scope Test_W8LR07_Coder_Missing_qualifying_project:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_Missing_qualifying_project:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals false
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $0.00
  assertion result.joint_filing_available = false
  assertion result.joint_filing_compliant = false

#[test]
declaration scope Test_W8LR07_Coder_Missing_donor_identified:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_Missing_donor_identified:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals false
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false

#[test]
declaration scope Test_W8LR07_Coder_Missing_purpose_stated:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_Missing_purpose_stated:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals false
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false

#[test]
declaration scope Test_W8LR07_Coder_Missing_amount_and_date_reported:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_Missing_amount_and_date_reported:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals false
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false

#[test]
declaration scope Test_W8LR07_Coder_InKind:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_InKind:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals false
  definition result.amount_and_date_reported equals false
  definition result.authentic_in_kind_document equals true
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = true

#[test]
declaration scope Test_W8LR07_Coder_NoDocument:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Test_W8LR07_Coder_NoDocument:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals false
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
  assertion result.patronage_reduction = $1,000.00
  assertion result.joint_filing_available = true
  assertion result.joint_filing_compliant = false
```

## Entradas que deben fallar por aserción · ADR 083 §2

Ejecutar cada ámbito `Reject_` por separado con `catala interpret --whole-program -s`.

```catala
declaration scope Reject_W8LR07_Coder_NegativePrior:
  output result scope Isd_la_rioja_micropatronage.IsdLaRiojaMicropatronage

scope Reject_W8LR07_Coder_NegativePrior:
  definition result.taxable_base equals $1,000.00
  definition result.registered_patronage_recipient equals true
  definition result.qualifying_project equals true
  definition result.previous_annual_gifts equals -$0.01
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals Present content |2027-01-31|
  definition result.donor_identified equals true
  definition result.purpose_stated equals true
  definition result.cash_gift equals true
  definition result.amount_and_date_reported equals true
  definition result.authentic_in_kind_document equals false
```
