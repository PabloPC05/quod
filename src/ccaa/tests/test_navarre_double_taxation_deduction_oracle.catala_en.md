> Using Navarre_double_taxation_deduction

# Tests (Oracle) — Navarra W2-NA-38..40

**Oracle ciego.** Las expectativas se calcularon desde los artículos fijados del TRLFIRPF de Navarra y las interfaces congeladas de `docs/wave2_backlog/navarra.json`.

## W2-NA-39 — art. 67

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA39_Foreign_Tax_Is_Lesser:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction
scope Test_Oracle_Navarre_W2NA39_Foreign_Tax_Is_Lesser:
  # Foreign payment is 50; 1000 / (800 + 200) = 100%, so the alternative cap is 1000.
  definition result.foreign_tax_paid equals $50.00
  definition result.savings_net_tax_liability equals $0.00
  definition result.general_net_tax_liability equals $1000.00
  definition result.general_taxable_base equals $800.00
  definition result.savings_taxable_base equals $200.00
  definition result.foreign_income_general equals $1000.00
  definition result.foreign_income_savings equals $0.00
  assertion result.double_taxation_deduction = $50.00
  assertion result.effective_average_tax_rate = Present content 1.0
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA39_Rate_Amount_Is_Lesser:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction
scope Test_Oracle_Navarre_W2NA39_Rate_Amount_Is_Lesser:
  # 125% × 1000 foreign income = 1250, less than foreign tax paid.
  definition result.foreign_tax_paid equals $2,000.00
  definition result.savings_net_tax_liability equals $0.00
  definition result.general_net_tax_liability equals $1000.00
  definition result.general_taxable_base equals $800.00
  definition result.savings_taxable_base equals $200.00
  definition result.foreign_income_general equals $1000.00
  definition result.foreign_income_savings equals $0.00
  assertion result.double_taxation_deduction = $1,250.00
  assertion result.effective_average_tax_rate = Present content 1.0
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA39_Zero_General_Base:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction
scope Test_Oracle_Navarre_W2NA39_Zero_General_Base:
  # The general denominator is zero; savings ratio is 1000 / 200 = 500%, rounded to two percentage decimals.
  definition result.foreign_tax_paid equals $50.00
  definition result.savings_net_tax_liability equals $0.00
  definition result.general_net_tax_liability equals $1000.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $200.00
  definition result.foreign_income_general equals $100.00
  definition result.foreign_income_savings equals $0.00
  assertion result.double_taxation_deduction = $0.00
  assertion result.effective_average_tax_rate = Present content 5.0
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA39_Zero_Savings_Base:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction
scope Test_Oracle_Navarre_W2NA39_Zero_Savings_Base:
  # Savings denominator zero; general ratio is 100%.
  definition result.foreign_tax_paid equals $50.00
  definition result.savings_net_tax_liability equals $0.00
  definition result.general_net_tax_liability equals $500.00
  definition result.general_taxable_base equals $500.00
  definition result.savings_taxable_base equals $0.00
  definition result.foreign_income_general equals $100.00
  definition result.foreign_income_savings equals $0.00
  assertion result.double_taxation_deduction = $50.00
  assertion result.effective_average_tax_rate = Present content 1.0
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA39_Zero_Bases:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction
scope Test_Oracle_Navarre_W2NA39_Zero_Bases:
  # No applicable taxable base means the rate for that category is absent and no base-related deduction can result.
  definition result.foreign_tax_paid equals $50.00
  definition result.savings_net_tax_liability equals $0.00
  definition result.general_net_tax_liability equals $500.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.foreign_income_general equals $100.00
  definition result.foreign_income_savings equals $0.00
  assertion result.double_taxation_deduction = $0.00
  assertion result.effective_average_tax_rate = Absent
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA39_Negative_Foreign_Tax:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction
scope Test_Oracle_Navarre_W2NA39_Negative_Foreign_Tax:
  # Negative money exercises the floor on a deduction.
  definition result.foreign_tax_paid equals -$50.00
  definition result.savings_net_tax_liability equals $0.00
  definition result.general_net_tax_liability equals $1000.00
  definition result.general_taxable_base equals $800.00
  definition result.savings_taxable_base equals $200.00
  definition result.foreign_income_general equals $1000.00
  definition result.foreign_income_savings equals $0.00
  assertion result.double_taxation_deduction = $0.00
  assertion result.effective_average_tax_rate = Present content 1.0
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA39_Separate_Savings_Rate:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction
scope Test_Oracle_Navarre_W2NA39_Separate_Savings_Rate:
  definition result.foreign_tax_paid equals $500.00
  definition result.general_net_tax_liability equals $0.00
  definition result.savings_net_tax_liability equals $500.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $200.00
  assertion result.double_taxation_deduction = $100.00
  assertion result.effective_average_tax_rate = Present content 0.5
```
