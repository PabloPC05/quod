> Using Itsgf_tax_due

# Tests (Coder) — W5-IP-25 Cuota a ingresar ITSGF y obligación de declarar

```catala
#[test]
declaration scope Test_ItsgfTaxDue_IPPaidBelowRemainder:
  output result scope Itsgf_tax_due.ItsgfTaxDue
scope Test_ItsgfTaxDue_IPPaidBelowRemainder:
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $100.00
  definition result.ceuta_melilla_bonus equals $50.00
  definition result.ip_tax_actually_paid equals $200.00
  assertion result.quota_after_deductions = $850.00
  assertion result.ip_quota_deductible = $200.00
  assertion result.tax_due = $650.00

#[test]
declaration scope Test_ItsgfTaxDue_IPPaidZero:
  output result scope Itsgf_tax_due.ItsgfTaxDue
scope Test_ItsgfTaxDue_IPPaidZero:
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $100.00
  definition result.ceuta_melilla_bonus equals $50.00
  definition result.ip_tax_actually_paid equals $0.00
  assertion result.ip_quota_deductible = $0.00
  assertion result.tax_due = $850.00

#[test]
declaration scope Test_ItsgfTaxDue_IPPaidBelowRemainderByCent:
  output result scope Itsgf_tax_due.ItsgfTaxDue
scope Test_ItsgfTaxDue_IPPaidBelowRemainderByCent:
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $100.00
  definition result.ceuta_melilla_bonus equals $50.00
  definition result.ip_tax_actually_paid equals $849.99
  assertion result.ip_quota_deductible = $849.99
  assertion result.tax_due = $0.01

#[test]
declaration scope Test_ItsgfTaxDue_IPPaidAtRemainder:
  output result scope Itsgf_tax_due.ItsgfTaxDue
scope Test_ItsgfTaxDue_IPPaidAtRemainder:
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $100.00
  definition result.ceuta_melilla_bonus equals $50.00
  definition result.ip_tax_actually_paid equals $850.00
  assertion result.ip_quota_deductible = $850.00
  assertion result.tax_due = $0.00

#[test]
declaration scope Test_ItsgfTaxDue_IPPaidAboveRemainder:
  output result scope Itsgf_tax_due.ItsgfTaxDue
scope Test_ItsgfTaxDue_IPPaidAboveRemainder:
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $100.00
  definition result.ceuta_melilla_bonus equals $50.00
  definition result.ip_tax_actually_paid equals $850.01
  assertion result.ip_quota_deductible = $850.00
  assertion result.tax_due = $0.00

#[test]
declaration scope Test_ItsgfTaxDue_NoNegativeBalance:
  output result scope Itsgf_tax_due.ItsgfTaxDue
scope Test_ItsgfTaxDue_NoNegativeBalance:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $250.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.ip_tax_actually_paid equals $500.00
  assertion result.quota_after_deductions = $0.00
  assertion result.ip_quota_deductible = $0.00
  assertion result.tax_due = $0.00

#[test]
declaration scope Test_ItsgfFiling_Due:
  output result scope Itsgf_tax_due.ItsgfFilingObligation
scope Test_ItsgfFiling_Due:
  definition result.tax_due equals $0.01
  definition result.ip_revenue_ceded_to_community equals false
  assertion result.filing_obligation = true
  assertion result.exempt_from_filing = false

#[test]
declaration scope Test_ItsgfFiling_NoDue_StateRevenue:
  output result scope Itsgf_tax_due.ItsgfFilingObligation
scope Test_ItsgfFiling_NoDue_StateRevenue:
  definition result.tax_due equals $0.00
  definition result.ip_revenue_ceded_to_community equals false
  assertion result.filing_obligation = false
  assertion result.exempt_from_filing = true
#[test]
declaration scope Test_ItsgfTaxDue_NegativeMoney:
  output result scope Itsgf_tax_due.ItsgfTaxDue
scope Test_ItsgfTaxDue_NegativeMoney:
  definition result.net_gross_tax equals -$1.00
  definition result.foreign_tax_deduction equals -$2.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.ip_tax_actually_paid equals -$3.00
  assertion result.quota_after_deductions = $0.00
  assertion result.ip_quota_deductible = $0.00
  assertion result.tax_due = $0.00

```
