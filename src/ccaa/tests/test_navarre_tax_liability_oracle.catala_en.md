> Using Navarre_tax_liability

# Tests (Oracle) — Navarra W2-NA-38..40

**Oracle ciego.** Las expectativas se calcularon desde los artículos fijados del TRLFIRPF de Navarra y las interfaces congeladas de `docs/wave2_backlog/navarra.json`.

## W2-NA-38 — arts. 61 y 66

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA38_Deductions_Partial:
  output result scope Navarre_tax_liability.NavarreTaxLiability
scope Test_Oracle_Navarre_W2NA38_Deductions_Partial:
  # 100 - 20 = 80; 80 - 10 - 30 - 5 - 3 - 2 = 30.
  definition result.gross_tax equals $100.00
  definition result.total_deductions equals $20.00
  definition result.double_taxation_deduction equals $10.00
  definition result.withholdings_and_payments_on_account equals $30.00
  definition result.installment_payments equals $5.00
  definition result.transparency_and_image_rights_deductions equals $3.00
  definition result.nonresident_tax_paid_on_residence_change equals $2.00
  assertion result.net_tax_liability = $80.00
  assertion result.differential_tax_due = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA38_Net_Floor_Zero:
  output result scope Navarre_tax_liability.NavarreTaxLiability
scope Test_Oracle_Navarre_W2NA38_Net_Floor_Zero:
  # Art. 61 prohibits a negative net liability; the differential starts at zero.
  definition result.gross_tax equals $10.00
  definition result.total_deductions equals $10.01
  definition result.double_taxation_deduction equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.installment_payments equals $0.00
  definition result.transparency_and_image_rights_deductions equals $0.00
  definition result.nonresident_tax_paid_on_residence_change equals $0.00
  assertion result.net_tax_liability = $0.00
  assertion result.differential_tax_due = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA38_Differential_Refund:
  output result scope Navarre_tax_liability.NavarreTaxLiability
scope Test_Oracle_Navarre_W2NA38_Differential_Refund:
  # 100 - 20 - 30 - 5 - 3 - 52 = -10; art. 66 does not impose a floor.
  definition result.gross_tax equals $100.00
  definition result.total_deductions equals $0.00
  definition result.double_taxation_deduction equals $20.00
  definition result.withholdings_and_payments_on_account equals $30.00
  definition result.installment_payments equals $5.00
  definition result.transparency_and_image_rights_deductions equals $3.00
  definition result.nonresident_tax_paid_on_residence_change equals $52.00
  assertion result.net_tax_liability = $100.00
  assertion result.differential_tax_due = -$10.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA38_Negative_Gross:
  output result scope Navarre_tax_liability.NavarreTaxLiability
scope Test_Oracle_Navarre_W2NA38_Negative_Gross:
  # Negative gross input exercises negative_money and the statutory nonnegative net floor.
  definition result.gross_tax equals -$10.00
  definition result.total_deductions equals $0.00
  definition result.double_taxation_deduction equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.installment_payments equals $0.00
  definition result.transparency_and_image_rights_deductions equals $0.00
  definition result.nonresident_tax_paid_on_residence_change equals $0.00
  assertion result.net_tax_liability = $0.00
  assertion result.differential_tax_due = $0.00
```
